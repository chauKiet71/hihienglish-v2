import test from "node:test";
import assert from "node:assert/strict";
import { normalizeStudyState } from "../src/lib/storage.ts";
const item = { id: "custom-11111111-1111-4111-8111-111111111111", vi: "Xin chào", en: "Hello.", explanation: "Lời chào." };
test("custom sentences survive reload with drafts and separate completion", () => {
  const state = normalizeStudyState({ customSentences: [item], customCompleted: [item.id, "unknown"], completed: [item.id], drafts: { [item.id]: ["Hello"] } });
  assert.deepEqual(state.customSentences, [item]);
  assert.deepEqual(state.customCompleted, [item.id]);
  assert.deepEqual(state.completed, []);
  assert.deepEqual(state.drafts[item.id], ["Hello"]);
});
test("custom storage rejects malformed and duplicate records", () => {
  const state = normalizeStudyState({ customSentences: [item, item, { ...item, id: "bad" }, { ...item, en: 123 }] });
  assert.equal(state.customSentences?.length, 1);
});
