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
test("topic Pro locks all children including explicit free sentences without affecting another level", () => {
  const snapshot = { access: { "topic-A1-1": "pro" as const, lesson: "free" as const, sentence: "free" as const }, hasPro: false };
  assert.equal(canStudySentence(snapshot, lesson, sentence), false);
  assert.equal(canStudySentence(snapshot, { ...lesson, level: "A2" }, sentence), true);
  assert.equal(canStudySentence({ ...snapshot, hasPro: true }, lesson, sentence), true);
  assert.equal(canStudySentence({ ...snapshot, access: { ...snapshot.access, "topic-A1-1": "free" } }, lesson, sentence), true);
});
