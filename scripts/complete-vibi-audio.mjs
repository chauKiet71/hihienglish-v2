import { spawn } from "node:child_process";
import { readdir, writeFile } from "node:fs/promises";
import path from "node:path";

const credentialsFile = process.argv[2];
if (!credentialsFile) throw new Error("Usage: node scripts/complete-vibi-audio.mjs <credentials-file>");
const root = process.cwd();
function run(script, ...args) {
  return new Promise((resolve, reject) => {
    const child = spawn(process.execPath, [path.join(root, "scripts", script), ...args], { cwd: root, stdio: "inherit", windowsHide: true });
    child.on("error", reject);
    child.on("close", code => code === 0 ? resolve() : reject(new Error(`${script} exited ${code}`)));
  });
}

await run("generate-vibi-batches.mjs", credentialsFile);
await run("generate-vibi-audio.mjs", credentialsFile, "all");
await run("generate-lesson-imports.mjs");
const files = (await readdir(path.join(root, "public", "audio", "lessons"))).filter(name => /^(a1|a2|b1|b2|c1|c2)-\d{2}-\d{2}-\d{2}\.mp3$/.test(name));
const complete = files.length === 20740;
await writeFile(path.join(root, "audio-completion-status.json"), JSON.stringify({ complete, files: files.length, expected: 20740, checkedAt: new Date().toISOString() }, null, 2));
if (!complete) throw new Error(`Only ${files.length}/20740 audio files found.`);
console.log(`All ${files.length} lesson audio files are ready.`);
