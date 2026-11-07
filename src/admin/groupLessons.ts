import type { Lesson, Level } from "../data/lessons";

export type TopicGroup = { key: string; level: Level; number: number; name: string; lessons: Lesson[] };
export function groupLessons(lessons: Lesson[]): TopicGroup[] {
  const groups = new Map<string, TopicGroup>();
  for (const lesson of lessons) {
    const number = lesson.topicNumber ?? 1;
    const key = `${lesson.level}:${number}`;
    let group = groups.get(key);
    if (!group) {
      group = { key, level: lesson.level, number, name: lesson.topic ?? "Bài học hiện có", lessons: [] };
      groups.set(key, group);
    }
    group.lessons.push(lesson);
  }
  return [...groups.values()].sort((a, b) => a.level.localeCompare(b.level) || a.number - b.number)
    .map(group => ({ ...group, lessons: [...group.lessons].sort((a, b) => (a.lessonNumber ?? 0) - (b.lessonNumber ?? 0) || a.id.localeCompare(b.id)) }));
}
