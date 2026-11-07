import { appendFile, mkdir, readFile, readdir, stat, writeFile } from "node:fs/promises";
import { spawn } from "node:child_process";
import path from "node:path";

const credentialsFile = process.argv[2];
const selectedBatch = process.argv[3];
if (!credentialsFile) throw new Error("Usage: npm run audio:batch:vibi -- <credentials-file>");
const credentials = await readFile(credentialsFile, "utf8");
const field = name => credentials.split(/\r?\n/).find(line => line.toLowerCase().startsWith(`${name}:`))?.split(":", 2)[1]?.trim();
const key = field("api key");
const voiceId = field("id voice");
if (!key || !voiceId) throw new Error("Credentials file needs 'API key:' and 'id voice:' lines.");

const root = process.cwd();
const output = path.join(root, "public", "audio", "lessons");
const cache = path.join(root, "content", "vibi-audio-batches");
const ledgerPath = path.join(cache, "tasks.jsonl");
const statusPath = path.join(root, "audio-batch-status.json");
await mkdir(output, { recursive: true });
await mkdir(cache, { recursive: true });
const tasks = new Map();
try {
  for (const line of (await readFile(ledgerPath, "utf8")).split(/\r?\n/)) {
    if (line) { const item = JSON.parse(line); tasks.set(item.batchId, item.taskId); }
  }
} catch (error) { if (error.code !== "ENOENT") throw error; }

const batches = [];
for (const level of ["a1", "a2", "b1", "b2", "c1", "c2"]) {
  const folder = path.join(root, "content", "lessons", level);
  for (const file of (await readdir(folder)).filter(name => new RegExp(`^${level}-\\d{2}-\\d{2}\\.json$`).test(name)).sort()) {
    const lesson = JSON.parse(await readFile(path.join(folder, file), "utf8"));
    const missing = [];
    for (const sentence of lesson.sentences) {
      const target = path.join(output, `${sentence.id}.mp3`);
      if (!(await stat(target).then(info => info.size > 100, () => false))) missing.push(sentence);
    }
    if (missing.length > 1) batches.push({ id: lesson.id, sentences: missing });
  }
}
if (selectedBatch) {
  const match = batches.find(batch => batch.id === selectedBatch);
  if (!match) throw new Error(`No incomplete batch named ${selectedBatch}`);
  batches.splice(0, batches.length, match);
}
console.log(`Batches to create: ${batches.length}.`);
const headers = { "xi-api-key": key, Accept: "application/json" };
const pause = ms => new Promise(resolve => setTimeout(resolve, ms));
let nextSubmission = Date.now();
async function request(url, options = {}) {
  for (let attempt = 0; attempt < 6; attempt++) {
    try {
      const response = await fetch(url, { ...options, headers: { ...headers, ...options.headers }, signal: AbortSignal.timeout(60000) });
      if (response.ok) return response;
      const body = (await response.text()).slice(0, 300);
      if (![429, 500, 502, 503, 504].includes(response.status)) throw new Error(`${response.status} ${body}`);
      if (attempt === 5) throw new Error(`${response.status} ${body}`);
      await pause(response.status === 429 ? 60000 : 1000 * 2 ** attempt);
    } catch (error) {
      if (attempt === 5 || /\b(400|401|402|403)\b/.test(error.message)) throw error;
      await pause(1000 * 2 ** attempt);
    }
  }
}
async function pace() {
  const now = Date.now();
  const delay = Math.max(0, nextSubmission - now);
  nextSubmission = Math.max(now, nextSubmission) + 1700;
  await pause(delay);
}
function cuesFromSrt(srt) {
  return srt.replace(/\r/g, "").trim().split(/\n\s*\n/).map(block => {
    const lines = block.split("\n");
    const match = lines[1]?.match(/^(\d\d):(\d\d):(\d\d),(\d\d\d) --> (\d\d):(\d\d):(\d\d),(\d\d\d)$/);
    if (!match) throw new Error("Invalid SRT timecode");
    const time = offset => Number(match[offset]) * 3600 + Number(match[offset + 1]) * 60 + Number(match[offset + 2]) + Number(match[offset + 3]) / 1000;
    return { start: time(1), end: time(5), text: lines.slice(2).join(" ").trim() };
  });
}
const normalize = text => text.toLowerCase().replace(/[^\p{L}\p{N}]/gu, "");
function runFfmpeg(args) {
  return new Promise((resolve, reject) => {
    const child = spawn(process.env.FFMPEG_PATH || "ffmpeg", args, { windowsHide: true });
    let error = "";
    child.stderr.on("data", chunk => { error += chunk.toString().slice(-1000); });
    child.on("error", reject);
    child.on("close", code => code === 0 ? resolve() : reject(new Error(`ffmpeg exit ${code}: ${error.slice(-500)}`)));
  });
}
async function generate(batch) {
  let taskId = tasks.get(batch.id);
  if (!taskId) {
    await pace();
    const response = await request(`https://api.vibi.pro/v1/text-to-speech/${encodeURIComponent(voiceId)}`, {
      method: "POST", headers: { "Content-Type": "application/json" },
      body: JSON.stringify({ text: batch.sentences.map(item => item.en).join("\n\n"), model_id: "eleven_multilingual_v2", provider: "elevenlabs", language_code: "en", export_transcript: true }),
    });
    const task = await response.json();
    if (!task.id) throw new Error("Vibi returned no task ID");
    taskId = task.id;
    tasks.set(batch.id, taskId);
    await appendFile(ledgerPath, JSON.stringify({ batchId: batch.id, taskId }) + "\n");
  }
  let task;
  for (let attempt = 0; attempt < 120; attempt++) {
    task = await (await request(`https://api.vibi.pro/v1/history/${encodeURIComponent(taskId)}`)).json();
    if (task.status === "failed") throw new Error(`Vibi task failed: ${task.error ?? "unknown"}`);
    if (task.status === "completed") break;
    await pause(2000);
  }
  if (task?.status !== "completed") throw new Error("Vibi task still pending after four minutes");
  const audioPath = path.join(cache, `${batch.id}.mp3`);
  const srtPath = path.join(cache, `${batch.id}.srt`);
  for (const [urlValue, target] of [[task.result?.audio_url, audioPath], [task.result?.srt_url, srtPath]]) {
    const url = new URL(urlValue);
    if (url.protocol !== "https:" || url.hostname !== "api.vibi.pro") throw new Error("Unexpected download URL");
    if (!(await stat(target).then(info => info.size > 100, () => false))) {
      const response = await request(url.href);
      await writeFile(target, Buffer.from(await response.arrayBuffer()));
    }
  }
  const cues = cuesFromSrt(await readFile(srtPath, "utf8"));
  if (cues.length !== batch.sentences.length || cues.some((cue, i) => normalize(cue.text) !== normalize(batch.sentences[i].en))) {
    throw new Error(`SRT does not match ${batch.sentences.length} sentences; saved batch for review`);
  }
  const splits = batch.sentences.map((sentence, index) => {
    const start = index === 0 ? 0 : (cues[index - 1].end + cues[index].start) / 2;
    const end = index === cues.length - 1 ? cues[index].end + 0.15 : (cues[index].end + cues[index + 1].start) / 2;
    return { start, end, target: path.join(output, `${sentence.id}.mp3`) };
  });
  const filters = [`[0:a]asplit=${splits.length}${splits.map((_, i) => `[a${i}]`).join("")}`];
  for (let i = 0; i < splits.length; i++) filters.push(`[a${i}]atrim=start=${splits[i].start.toFixed(3)}:end=${splits[i].end.toFixed(3)},asetpts=PTS-STARTPTS[o${i}]`);
  const args = ["-hide_banner", "-loglevel", "error", "-y", "-i", audioPath, "-filter_complex", filters.join(";")];
  for (let i = 0; i < splits.length; i++) args.push("-map", `[o${i}]`, "-q:a", "3", splits[i].target);
  await runFfmpeg(args);
  return splits.length;
}

let next = 0;
let created = 0;
let failures = [];
async function status(state) {
  await writeFile(statusPath, JSON.stringify({ state, completedBatches: next - failures.length, totalBatches: batches.length, createdFiles: created, updatedAt: new Date().toISOString() }, null, 2));
}
async function worker() {
  while (next < batches.length) {
    const batch = batches[next++];
    for (;;) {
      try {
        created += await generate(batch);
        if (next % 10 === 0) { console.log(`Processed ${next}/${batches.length} batches; split ${created} sentences.`); await status("running"); }
        break;
      } catch (error) {
        console.error(`${batch.id}: ${error.message}`);
        if (/\b(401|403|invalid_api_key)\b/i.test(error.message)) throw error;
        if (/\b(402|quota|credit|balance|insufficient)\b/i.test(error.message)) {
          await status("waiting-for-credits");
          await pause(60 * 60 * 1000);
          continue;
        }
        failures.push({ id: batch.id, error: error.message });
        break;
      }
    }
  }
}
await status("running");
await Promise.all(Array.from({ length: Math.min(5, batches.length) }, () => worker()));
await status(failures.length ? "needs-individual-fallback" : "complete");
console.log(`Batch generation finished: ${created} files, ${failures.length} unmatched/failed batches.`);
if (failures.length) await writeFile(path.join(cache, "failures.json"), JSON.stringify(failures, null, 2));
