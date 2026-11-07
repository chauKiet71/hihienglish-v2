import type { Lesson, Sentence } from "../data/lessons";
export type ContentAccess = { access: Record<string, "free" | "pro">; hasPro: boolean };
export function canStudySentence(snapshot: ContentAccess, lesson: Lesson, sentence: Sentence) {
  return snapshot.hasPro || (snapshot.access[sentence.id] ?? snapshot.access[lesson.id] ?? "free") === "free";
}
