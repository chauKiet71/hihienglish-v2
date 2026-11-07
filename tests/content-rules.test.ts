import test from "node:test";
import assert from "node:assert/strict";
import { canStudySentence } from "../src/lib/contentAccess.ts";
const sentence = { id: "sentence", vi: "Xin chào", en: "Hello", explanation: "" };
const lesson = { id: "lesson", level: "A1" as const, title: "Hello", subtitle: "", grammar: "", icon: "book" as const, color: "mint", sentences: [sentence] };
test("sentence overrides inherit lesson rules and active Pro unlocks both", () => {
  assert.equal(canStudySentence({ access: { lesson: "pro" }, hasPro: false }, lesson, sentence), false);
  assert.equal(canStudySentence({ access: { lesson: "pro", sentence: "free" }, hasPro: false }, lesson, sentence), true);
  assert.equal(canStudySentence({ access: { lesson: "free", sentence: "pro" }, hasPro: false }, lesson, sentence), false);
  assert.equal(canStudySentence({ access: { lesson: "pro", sentence: "pro" }, hasPro: true }, lesson, sentence), true);
});
