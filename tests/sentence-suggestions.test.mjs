import test from "node:test";
import assert from "node:assert/strict";
import { sameOriginRequest, suggestSentences, validateSuggestions } from "../server/sentence-suggestions.mjs";
test("same-origin check handles Next internal hostname while rejecting foreign origins", () => {
  for (const host of ["localhost:3001", "127.0.0.1:3001", "example.ngrok-free.dev"]) {
    const origin = `${host.includes("ngrok") ? "https" : "http"}://${host}`;
    assert.equal(sameOriginRequest(new Request("http://0.0.0.0:3001/api/app/sentence-suggestions", { headers: { host, origin } })), true);
  }
  assert.equal(sameOriginRequest(new Request("http://0.0.0.0:3001/", { headers: { host: "localhost:3001", origin: "https://foreign.example" } })), false);
  assert.equal(sameOriginRequest(new Request("http://localhost:3001/")), false);
});
const suggestions = ["I would like a table for two.", "Can I book a table for two?", "I'd like to reserve a table for two."].map(en => ({ en, label: "Tự nhiên", explanation: "Cách đặt bàn." }));
test("AI suggestions use server credentials and validate three translations", async () => {
  let request;
  const result = await suggestSentences("Tôi muốn đặt bàn cho hai người", { key: "test-key", fetcher: async (url, options) => { request = { url, ...options }; return Response.json({ choices: [{ message: { content: JSON.stringify({ suggestions }) } }] }); } });
  assert.equal(result.length, 3);
  assert.equal(request.headers.Authorization, "Bearer test-key");
  assert.equal(JSON.parse(request.body).response_format.type, "json_schema");
});
test("invalid or duplicate AI responses cannot become suggestions", () => {
  assert.throws(() => validateSuggestions({ suggestions: suggestions.slice(0, 2) }));
  assert.throws(() => validateSuggestions({ suggestions: [suggestions[0], suggestions[0], suggestions[1]] }));
  assert.throws(() => validateSuggestions({ suggestions: [{ en: "" }, ...suggestions.slice(1)] }));
});
test("missing configuration and upstream failures return actionable errors", async () => {
  await assert.rejects(() => suggestSentences("Xin chào", { key: "" }), /chưa được cấu hình/);
  await assert.rejects(() => suggestSentences("Xin chào", { key: "test", fetcher: async () => new Response(null, { status: 429 }) }), /thử lại/);
});
