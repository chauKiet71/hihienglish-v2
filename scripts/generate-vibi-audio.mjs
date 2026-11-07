import { appendFile, mkdir, readFile, readdir, rename, stat, writeFile } from "node:fs/promises";
import path from "node:path";

const credentialsFile = process.argv[2];
const limitArg = process.argv[3] ?? "all";
const limit = limitArg === "all" ? Infinity : Number(limitArg);
if (!credentialsFile || !(limit === Infinity || (Number.isInteger(limit) && limit > 0))) {
  throw new Error("Usage: npm run audio:generate:vibi -- <credentials-file> [count|all]");
}
const credentials = await readFile(credentialsFile, "utf8");
const field = name => credentials.split(/\r?\n/).find(line => line.toLowerCase().startsWith(`${name}:`))?.split(":", 2)[1]?.trim();
const key = field("api key");
const voiceId = field("id voice");
if (!key || !voiceId) throw new Error("Credentials file needs 'API key:' and 'id voice:' lines.");

const root = process.cwd();
const output = path.join(root, "public", "audio", "lessons");
const ledgerPath = path.join(root, "content", "vibi-audio-tasks.jsonl");
await mkdir(output, { recursive: true });
const tasks = new Map();
try {
  for (const line of (await readFile(ledgerPath, "utf8")).split(/\r?\n/)) {
    if (line) { const entry = JSON.parse(line); if (entry.taskId) tasks.set(entry.sentenceId, entry.taskId); else tasks.delete(entry.sentenceId); }
  }
} catch (error) { if (error.code !== "ENOENT") throw error; }

const sentences = [];
for (const level of ["a1", "a2", "b1", "b2", "c1", "c2"]) {
  const folder = path.join(root, "content", "lessons", level);
  for (const file of (await readdir(folder)).filter(name => new RegExp(`^${level}-\\d{2}-\\d{2}\\.json$`).test(name)).sort()) {
    const lesson = JSON.parse(await readFile(path.join(folder, file), "utf8"));
    for (const sentence of lesson.sentences) {
      if (!sentence.id?.startsWith(`${level}-`) || !sentence.en) throw new Error(`Invalid sentence in ${file}`);
      const target = path.join(output, `${sentence.id}.mp3`);
      if (!(await stat(target).then(info => info.size > 100, () => false))) sentences.push({ ...sentence, target });
    }
  }
}
let queue = sentences.slice(0, limit);
console.log(`Missing recordings: ${sentences.length}; this run: ${queue.length}.`);

const headers = { "xi-api-key": key, Accept: "application/json" };
const pause = ms => new Promise(resolve => setTimeout(resolve, ms));
let nextSubmission = Date.now();
async function paceSubmission() {
  const now = Date.now();
  const delay = Math.max(0, nextSubmission - now);
  nextSubmission = Math.max(now, nextSubmission) + 1700;
  await pause(delay);
}
async function request(url, options = {}) {
  for (let attempt = 0; attempt < 5; attempt++) {
    const response = await fetch(url, { ...options, headers: { ...headers, ...options.headers }, signal: AbortSignal.timeout(45000) });
    if (response.ok) return response;
    const body = (await response.text()).slice(0, 300);
    if (![429, 500, 502, 503, 504].includes(response.status) || attempt === 4) throw new Error(`${response.status} ${body}`);
    await pause(response.status === 429 ? 60000 : 1000 * 2 ** attempt);
  }
}

let completed = 0;
let next = 0;
let quotaWait = false;
let failures = [];
const statusPath = path.join(root, "audio-generation-status.json");
async function writeStatus(state) {
  await writeFile(statusPath, JSON.stringify({ state, completed, remaining: sentences.length - completed, total: sentences.length, updatedAt: new Date().toISOString() }, null, 2));
}
async function generate(sentence) {
  let taskId = tasks.get(sentence.id);
  if (!taskId) {
    await paceSubmission();
    const response = await request(`https://api.vibi.pro/v1/text-to-speech/${encodeURIComponent(voiceId)}`, {
      method: "POST",
      headers: { "Content-Type": "application/json" },
      body: JSON.stringify({ text: sentence.en, model_id: "eleven_multilingual_v2", provider: "elevenlabs", language_code: "en" }),
    });
    const task = await response.json();
    if (!task.id) throw new Error(`No task ID for ${sentence.id}`);
    taskId = task.id;
    tasks.set(sentence.id, taskId);
    await appendFile(ledgerPath, JSON.stringify({ sentenceId: sentence.id, taskId }) + "\n");
  }
  for (let attempt = 0; attempt < 120; attempt++) {
    const task = await (await request(`https://api.vibi.pro/v1/history/${encodeURIComponent(taskId)}`)).json();
    if (task.status === "failed") {
      tasks.delete(sentence.id);
      await appendFile(ledgerPath, JSON.stringify({ sentenceId: sentence.id, taskId: null }) + "\n");
      throw new Error(`Task failed for ${sentence.id}: ${task.error ?? "unknown"}`);
    }
    if (task.status === "completed") {
      const url = new URL(task.result?.audio_url);
      if (url.protocol !== "https:" || url.hostname !== "api.vibi.pro" || !url.pathname.startsWith("/audio/")) throw new Error(`Unexpected audio URL for ${sentence.id}`);
      const audio = await (await request(url.href)).arrayBuffer();
      const buffer = Buffer.from(audio);
      if (buffer.length < 100 || (buffer.toString("ascii", 0, 3) !== "ID3" && buffer[0] !== 0xff)) throw new Error(`Invalid MP3 for ${sentence.id}`);
      const temporary = `${sentence.target}.tmp`;
      await writeFile(temporary, buffer);
      await rename(temporary, sentence.target);
      return;
    }
    await pause(2000);
  }
  throw new Error(`Timed out waiting for ${sentence.id}; task ${taskId} is saved for retry.`);
}
async function worker() {
  while (next < queue.length) {
    const sentence = queue[next++];
    try {
      await generate(sentence);
      completed++;
      if (completed % 25 === 0 || completed === sentences.length) {
        console.log(`Completed ${completed}/${sentences.length}: ${sentence.id}`);
        await writeStatus("running");
      }
    } catch (error) {
      failures.push(sentence);
      console.error(`${sentence.id}: ${error.message}`);
      if (/\b(402|quota|credit|balance|insufficient)\b/i.test(error.message)) quotaWait = true;
      if (/\b(401|403|invalid_api_key)\b/i.test(error.message)) throw error;
    }
  }
}
await writeStatus("running");
while (queue.length) {
  next = 0;
  failures = [];
  quotaWait = false;
  await Promise.all(Array.from({ length: Math.min(5, queue.length) }, () => worker()));
  queue = failures;
  if (queue.length) {
    const delay = quotaWait ? 60 * 60 * 1000 : 60 * 1000;
    console.log(`Retrying ${queue.length} missing recordings after ${delay / 60000} minute(s).`);
    await writeStatus(quotaWait ? "waiting-for-credits" : "retrying");
    await pause(delay);
  }
}
await writeStatus("complete");
console.log(`All ${sentences.length} missing recordings created.`);
