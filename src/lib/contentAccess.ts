import type { Lesson, Sentence } from "../data/lessons";
export type ContentAccess = { access: Record<string, "free" | "pro">; hasPro: boolean };
export const topicAccessId = (level: string, number: number) => `topic-${level}-${number}`;
export function canStudySentence(snapshot: ContentAccess, lesson: Lesson, sentence: Sentence) {
  if (!snapshot.hasPro && snapshot.access[topicAccessId(lesson.level, lesson.topicNumber ?? 1)] === "pro") return false;
  return snapshot.hasPro || (snapshot.access[sentence.id] ?? snapshot.access[lesson.id] ?? "free") === "free";
}
