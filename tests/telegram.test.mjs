import test from "node:test";
import assert from "node:assert/strict";
import { escapeHtml, formatVietnamTime, newUserMessage, notifyNewUser, sendTelegramMessage } from "../server/telegram.mjs";

const env = { TELEGRAM_BOT_TOKEN: "123:abc", TELEGRAM_CHAT_ID: "-1001" };
const quiet = async fn => {
  const original = console.error;
  console.error = () => {};
  try { return await fn(); } finally { console.error = original; }
};

test("skips without calling fetch when env is missing", async () => {
  let calls = 0;
  const fetchImpl = async () => { calls++; return new Response("{}"); };
  assert.equal(await sendTelegramMessage("hi", { env: {}, fetchImpl }), false);
  assert.equal(await sendTelegramMessage("hi", { env: { TELEGRAM_BOT_TOKEN: "x" }, fetchImpl }), false);
  assert.equal(await sendTelegramMessage("hi", { env: { TELEGRAM_CHAT_ID: "1", TELEGRAM_BOT_TOKEN: "  " }, fetchImpl }), false);
  assert.equal(calls, 0);
});

test("posts sendMessage with HTML parse mode", async () => {
  let request;
  const fetchImpl = async (url, init) => { request = { url, init }; return new Response("{\"ok\":true}"); };
  assert.equal(await sendTelegramMessage("<b>x</b>", { env, fetchImpl }), true);
  assert.equal(request.url, "https://api.telegram.org/bot123:abc/sendMessage");
  assert.equal(request.init.method, "POST");
  const body = JSON.parse(request.init.body);
  assert.deepEqual(body, { chat_id: "-1001", text: "<b>x</b>", parse_mode: "HTML", disable_web_page_preview: true });
  assert.ok(request.init.signal instanceof AbortSignal);
});

test("does not throw when fetch rejects or returns an error", async () => {
  await quiet(async () => {
    assert.equal(await sendTelegramMessage("hi", { env, fetchImpl: async () => { throw new Error("network down"); } }), false);
    assert.equal(await sendTelegramMessage("hi", { env, fetchImpl: async () => new Response("bad", { status: 400 }) }), false);
    assert.equal(await notifyNewUser({ name: "A", email: "a@b.c", method: "Google" }, { env, fetchImpl: () => { throw new Error("sync"); } }), false);
  });
});

test("times out a slow Telegram request", async () => {
  const fetchImpl = (_url, init) => new Promise((_resolve, reject) => init.signal.addEventListener("abort", () => reject(init.signal.reason)));
  const started = Date.now();
  assert.equal(await quiet(() => sendTelegramMessage("hi", { env, fetchImpl, timeoutMs: 50 })), false);
  assert.ok(Date.now() - started < 2000);
});

test("escapes user input and uses Vietnam time", () => {
  assert.equal(escapeHtml("<a & b>"), "&lt;a &amp; b&gt;");
  const text = newUserMessage({ name: "<script>Tom & Jerry</script>", email: "t@x.vn", method: "Google", createdAt: new Date("2026-01-01T17:30:00Z") });
  assert.ok(text.includes("&lt;script&gt;Tom &amp; Jerry&lt;/script&gt;"));
  assert.ok(!text.includes("<script>"));
  assert.ok(text.includes("t@x.vn"));
  assert.match(formatVietnamTime(new Date("2026-01-01T17:30:00Z")), /00:30:00/);
  assert.match(formatVietnamTime(new Date("2026-01-01T17:30:00Z")), /02\/01\/2026/);
});
