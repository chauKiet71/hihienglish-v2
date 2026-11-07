import { useEffect, useMemo, useState } from "react";
import type { Dispatch, SetStateAction } from "react";
import { lessonBySentenceId, levels, sentenceById } from "./data/lessons";
import type { Lesson, Level, Sentence } from "./data/lessons";
import { canStudySentence } from "./lib/contentAccess";
import type { ContentAccess } from "./lib/contentAccess";
import type { StudyState } from "./lib/storage";

export type SavedItem = { sentence: Sentence; lesson: Lesson; savedIndex: number; locked: boolean };
export type SavedLessonGroup = { lesson: Lesson; items: SavedItem[] };
export type SavedTopicGroup = { key: string; level: Level; topic: string; lessons: SavedLessonGroup[]; count: number };
type Undo = { id: string; index: number; label: string };

export function useSavedViewModel(savedIds: string[], setStudy: Dispatch<SetStateAction<StudyState>>, access: ContentAccess | null = null) {
  const [query, setQuery] = useState("");
  const [level, setLevel] = useState<Level | "">("");
  const [topic, setTopic] = useState("");
  const [lessonId, setLessonId] = useState("");
  const [order, setOrder] = useState<"recent" | "path">("recent");
  const [undo, setUndo] = useState<Undo | null>(null);

  const items = useMemo(() => savedIds.flatMap((id, savedIndex) => {
    const sentence = sentenceById.get(id);
    const lesson = lessonBySentenceId.get(id);
    return sentence && lesson ? [{ sentence, lesson, savedIndex, locked: !access || !canStudySentence(access, lesson, sentence) }] : [];
  }), [savedIds, access]);

  const availableLevels = levels.filter(entry => items.some(item => item.lesson.level === entry.id));
  const availableTopics = Array.from(new Map(items
    .filter(item => !level || item.lesson.level === level)
    .map(item => [topicKey(item.lesson), { key: topicKey(item.lesson), name: item.lesson.topic ?? "Bài học hiện có" }] as const))
    .values());
  const availableLessons = Array.from(new Map(items
    .filter(item => (!level || item.lesson.level === level) && (!topic || topicKey(item.lesson) === topic))
    .map(item => [item.lesson.id, item.lesson] as const))
    .values());

  useEffect(() => {
    if (level && !availableLevels.some(entry => entry.id === level)) { setLevel(""); setTopic(""); setLessonId(""); }
    else if (topic && !availableTopics.some(entry => entry.key === topic)) { setTopic(""); setLessonId(""); }
    else if (lessonId && !availableLessons.some(entry => entry.id === lessonId)) setLessonId("");
  }, [level, topic, lessonId, availableLevels, availableTopics, availableLessons]);

  const normalizedQuery = query.trim().toLocaleLowerCase("vi");
  const filtered = items.filter(item =>
    (!level || item.lesson.level === level) &&
    (!topic || topicKey(item.lesson) === topic) &&
    (!lessonId || item.lesson.id === lessonId) &&
    (!normalizedQuery || `${item.sentence.vi} ${item.sentence.en} ${item.lesson.title} ${item.lesson.topic ?? ""}`.toLocaleLowerCase("vi").includes(normalizedQuery))
  ).sort((a, b) => order === "recent"
    ? b.savedIndex - a.savedIndex
    : levels.findIndex(entry => entry.id === a.lesson.level) - levels.findIndex(entry => entry.id === b.lesson.level)
      || (a.lesson.topicNumber ?? 1) - (b.lesson.topicNumber ?? 1)
      || (a.lesson.lessonNumber ?? 1) - (b.lesson.lessonNumber ?? 1)
      || a.sentence.id.localeCompare(b.sentence.id, "vi", { numeric: true }));

  const groups: SavedTopicGroup[] = [];
  for (const item of filtered) {
    const key = topicKey(item.lesson);
    let group = groups.find(entry => entry.key === key);
    if (!group) {
      group = { key, level: item.lesson.level, topic: item.lesson.topic ?? "Bài học hiện có", lessons: [], count: 0 };
      groups.push(group);
    }
    let lessonGroup = group.lessons.find(entry => entry.lesson.id === item.lesson.id);
    if (!lessonGroup) { lessonGroup = { lesson: item.lesson, items: [] }; group.lessons.push(lessonGroup); }
    lessonGroup.items.push(item);
    group.count++;
  }

  useEffect(() => {
    if (!undo) return;
    const timer = window.setTimeout(() => setUndo(null), 6500);
    return () => window.clearTimeout(timer);
  }, [undo]);

  function remove(item: SavedItem) {
    setUndo({ id: item.sentence.id, index: item.savedIndex, label: item.sentence.vi });
    setStudy(previous => ({ ...previous, saved: previous.saved.filter(id => id !== item.sentence.id) }));
  }
  function restore() {
    if (!undo) return;
    setStudy(previous => {
      if (previous.saved.includes(undo.id)) return previous;
      const saved = [...previous.saved];
      saved.splice(Math.min(undo.index, saved.length), 0, undo.id);
      return { ...previous, saved };
    });
    setUndo(null);
  }
  function clearFilters() { setQuery(""); setLevel(""); setTopic(""); setLessonId(""); }

  return {
    query, setQuery, level, setLevel: (next: Level | "") => { setLevel(next); setTopic(""); setLessonId(""); },
    topic, setTopic: (next: string) => { setTopic(next); setLessonId(""); },
    lessonId, setLessonId, order, setOrder,
    availableLevels, availableTopics, availableLessons,
    filtered, groups, quickReview: filtered.slice(0, 10).map(item => item.sentence),
    total: items.length, hasFilters: Boolean(query || level || topic || lessonId), clearFilters,
    remove, undo, restore,
  };
}

function topicKey(lesson: Lesson) { return `${lesson.level}:${lesson.topicNumber ?? 1}`; }
