import test from "node:test";
import assert from "node:assert/strict";
import { groupLessons } from "../src/admin/groupLessons.ts";
import type { Lesson } from "../src/data/lessons.ts";
const lesson = (id: string, level: "A1" | "A2", topicNumber: number, lessonNumber: number): Lesson => ({ id, level, topicNumber, lessonNumber, topic: "Topic", title: id, subtitle: "", icon: "book", color: "mint", grammar: "", sentences: [] });
test("topics remain distinct across levels and lessons sort numerically", () => {
  const groups = groupLessons([lesson("third", "A1", 1, 3), lesson("a2", "A2", 1, 1), lesson("first", "A1", 1, 1)]);
  assert.equal(groups.length, 2);
  assert.deepEqual(groups[0].lessons.map(item => item.id), ["first", "third"]);
  assert.equal(groups[1].key, "A2:1");
});
