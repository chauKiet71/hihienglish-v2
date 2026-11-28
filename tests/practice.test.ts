import test from "node:test";
import assert from "node:assert/strict";
import {
  currentStreak,
  isAnswerCorrect,
  localDateKey,
  matchedCharacters,
  initialWordInputs,
  insertWordText,
  isWordAnswerCorrect,
} from "../src/lib/practice.ts";
import { allSentences, lessons, levels } from "../src/data/lessons.ts";

test("reveals only matching characters at the corresponding positions", () => {
  assert.deepEqual(matchedCharacters("My nxme", "My name"), [
    true,
    true,
    true,
    true,
    false,
    true,
    true,
  ]);
  assert.deepEqual(matchedCharacters("XZ", "Hello"), [
    false,
    false,
    false,
    false,
    false,
  ]);
  assert.deepEqual(matchedCharacters("hello", "Hello."), [
    true,
    true,
    true,
    true,
    true,
    false,
  ]);
});

test("completion ignores periods and commas inside words", () => {
  assert.equal(isAnswerCorrect("Hello", "Hello,"), true);
  assert.equal(isAnswerCorrect("Hello,", "Hello,"), true);
  assert.equal(isAnswerCorrect("Mr", "Mr."), true);
  assert.equal(isAnswerCorrect("US", "U.S."), true);
  assert.equal(isAnswerCorrect("3000", "3,000"), true);
  assert.equal(isAnswerCorrect("Yes I do", "Yes, I do."), true);
  assert.equal(isAnswerCorrect("", "Hello,"), false);
  assert.equal(isAnswerCorrect(",", "Hello,"), false);
});

test("completion accepts case, terminal punctuation, surrounding and repeated whitespace", () => {
  assert.equal(
    isAnswerCorrect("  my name IS   Anna  ", "My name is Anna."),
    true,
  );
  assert.equal(isAnswerCorrect("Let’s go!", "Let's go."), true);
  assert.equal(
    isAnswerCorrect("Where are you from", "Where are you from?"),
    true,
  );
});

test("wrong, incomplete or rearranged answers never complete a sentence", () => {
  assert.equal(isAnswerCorrect("", "Hello."), false);
  assert.equal(isAnswerCorrect("My name is Ann", "My name is Anna."), false);
  assert.equal(isAnswerCorrect("My name are Anna.", "My name is Anna."), false);
  assert.equal(isAnswerCorrect("Anna is my name.", "My name is Anna."), false);
  assert.equal(isAnswerCorrect("Hello extra", "Hello."), false);
});

test("streak handles today, yesterday, gaps and year boundaries", () => {
  const now = new Date(2026, 0, 2, 12);
  assert.equal(
    currentStreak(["2025-12-31", "2026-01-01", "2026-01-02"], now),
    3,
  );
  assert.equal(currentStreak(["2025-12-31", "2026-01-01"], now), 2);
  assert.equal(currentStreak(["2025-12-31"], now), 0);
  assert.equal(currentStreak([], now), 0);
  assert.equal(localDateKey(new Date(2026, 10, 2)), "2026-11-02");
});

test("word inputs preserve empty cells and migrate old unfinished drafts", () => {
  assert.deepEqual(
    initialWordInputs(["My", "", "is", ""], "My name is Anna."),
    ["My", "", "is", ""],
  );
  assert.deepEqual(initialWordInputs("My name", "My name is Anna."), [
    "My",
    "name",
    "",
    "",
  ]);
  assert.deepEqual(initialWordInputs("My name is Anna.", "My name is Anna."), [
    "",
    "",
    "",
    "",
  ]);
  assert.deepEqual(
    initialWordInputs(["My", "name", "is", "Anna"], "My name is Anna."),
    ["", "", "", ""],
  );
});

test("word completion requires every cell in the correct position", () => {
  assert.equal(
    isWordAnswerCorrect(["my", "name", "is", "Anna"], "My name is Anna."),
    true,
  );
  assert.equal(
    isWordAnswerCorrect(["My", "", "name", "is Anna."], "My name is Anna."),
    false,
  );
  assert.equal(
    isWordAnswerCorrect(["My", "name", "is", "Ann"], "My name is Anna."),
    false,
  );
  assert.equal(
    isWordAnswerCorrect(["My", "name", "is"], "My name is Anna."),
    false,
  );
});

test("pasting distributes words and retains overflow so extra words cannot pass", () => {
  const blank = ["", "", "", ""];
  assert.deepEqual(insertWordText(blank, 0, "My name is Anna."), [
    "My",
    "name",
    "is",
    "Anna.",
  ]);
  assert.deepEqual(insertWordText(["My", "", "", ""], 1, "name is"), [
    "My",
    "name",
    "is",
    "",
  ]);
  const overflow = insertWordText(blank, 0, "My name is Anna. extra");
  assert.deepEqual(overflow, ["My", "name", "is", "Anna. extra"]);
  assert.equal(isWordAnswerCorrect(overflow, "My name is Anna."), false);
});

test("all six levels have valid 10–20-sentence lessons and unique IDs", () => {
  assert.equal(levels.length, 6);
  for (const level of levels)
    assert.ok(lessons.some((lesson) => lesson.level === level.id));
  assert.ok(lessons.every((lesson) => lesson.topic !== "Bài học trước đây"));
  assert.equal(
    new Set(lessons.map((lesson) => lesson.id)).size,
    lessons.length,
  );
  assert.equal(
    new Set(allSentences.map((sentence) => sentence.id)).size,
    allSentences.length,
  );
  for (const lesson of lessons) {
    assert.ok(
      lesson.sentences.length >= 10 && lesson.sentences.length <= 20,
      lesson.id,
    );
    for (const sentence of lesson.sentences) {
      assert.ok(
        sentence.vi && sentence.en && sentence.explanation,
        sentence.id,
      );
      assert.equal(isAnswerCorrect(sentence.en, sentence.en), true);
      assert.equal(
        matchedCharacters(sentence.en, sentence.en).every(Boolean),
        true,
      );
    }
  }
});
