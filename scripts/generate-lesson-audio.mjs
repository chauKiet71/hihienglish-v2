import { mkdir, readFile, writeFile, access, readdir } from "node:fs/promises";
import path from "node:path";

const selectedLevel = process.argv[2]?.toLowerCase();
const limitArg = process.argv[3] ?? "20";
const limit = limitArg === "all" ? Infinity : Number(limitArg);
const levels = ["a1", "a2", "b1", "b2", "c1", "c2"];
if (![...levels, "all"].includes(selectedLevel) || !(limit === Infinity || (Number.isInteger(limit) && limit >= 1))) {
  throw new Error("Usage: npm run audio:generate -- <a1|a2|b1|b2|c1|c2|all> <count|all>");
}
const credentials = process.env.ELEVENLABS_CREDENTIALS_FILE
  ? await readFile(process.env.ELEVENLABS_CREDENTIALS_FILE, "utf8")
  : "";
const credential = label => credentials.split(/\r?\n/).find(line => line.toLowerCase().startsWith(`${label}:`))?.split(":", 2)[1]?.trim();
const key = process.env.ELEVENLABS_API_KEY || credential("api key");
const voiceId = process.env.ELEVENLABS_VOICE_ID || credential("id voice");
if (!key || !voiceId) throw new Error("Set ELEVENLABS_API_KEY and ELEVENLABS_VOICE_ID, or ELEVENLABS_CREDENTIALS_FILE.");

const root = process.cwd();
const output = path.join(root, "public", "audio", "lessons");
await mkdir(output, { recursive: true });
let created = 0;
for (const level of selectedLevel === "all" ? levels : [selectedLevel]) {
const source = path.join(root, "content", "lessons", level);
const files = (await readdir(source)).filter(name => new RegExp(`^${level}-\\d{2}-\\d{2}\\.json$`).test(name)).sort();
for (const file of files) {
  const lesson = JSON.parse(await readFile(path.join(source, file), "utf8"));
  for (const sentence of lesson.sentences) {
    if (created >= limit) break;
    if (!sentence.id?.startsWith(`${level}-`) || !sentence.en) throw new Error(`Invalid sentence in ${file}`);
    const target = path.join(output, `${sentence.id}.mp3`);
    try { await access(target); continue; } catch { /* Generate missing audio only. */ }
    const response = await fetch(`https://api.elevenlabs.io/v1/text-to-speech/${encodeURIComponent(voiceId)}?output_format=mp3_44100_128`, {
      method: "POST",
      headers: { "xi-api-key": key, "Content-Type": "application/json" },
      body: JSON.stringify({ text: sentence.en, model_id: "eleven_multilingual_v2" }),
    });
    if (!response.ok) throw new Error(`ElevenLabs returned ${response.status} while generating ${sentence.id}: ${(await response.text()).slice(0, 300)}`);
    await writeFile(target, Buffer.from(await response.arrayBuffer()));
    created++;
    console.log(`${created}/${limit === Infinity ? "all" : limit} ${sentence.id}`);
  }
  if (created >= limit) break;
}
if (created >= limit) break;
}
console.log(`Created ${created} audio files. Run npm run content:build and rebuild the web app to index them.`);
