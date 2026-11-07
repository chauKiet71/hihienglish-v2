import { lessons, sentenceById } from "../data/lessons.ts";
import type { SentenceDraft } from "./practice";

export interface StudyState {
  customSentences?: import("../data/lessons").Sentence[];
  customCompleted?: string[];
  saved: string[];
  completed: string[];
  drafts: Record<string, SentenceDraft>;
  positions: Record<string, number>;
  days: string[];
  sound: boolean;
  lastLesson: string | null;
}
export const STORAGE_KEY = "hihi-english-v1";
export const initialStudyState: StudyState = {
  saved: [],
  completed: [],
  drafts: {},
  positions: {},
  days: [],
  sound: true,
  lastLesson: null,
};

export function loadStudyState(): { state: StudyState; unavailable: boolean } {
  try {
    const raw = localStorage.getItem(STORAGE_KEY);
    if (!raw) return { state: initialStudyState, unavailable: false };
    return { state: normalizeStudyState(JSON.parse(raw)), unavailable: false };
  } catch {
    return { state: initialStudyState, unavailable: true };
  }
}

export function normalizeStudyState(parsed: unknown): StudyState {
    if (!parsed || typeof parsed !== "object") return initialStudyState;
    const value = parsed as Record<string, unknown>;
    const customSentences = Array.isArray(value.customSentences) ? value.customSentences.filter((item): item is import("../data/lessons").Sentence =>
      item && typeof item.id === "string" && /^custom-[a-f0-9-]{36}$/.test(item.id) && typeof item.vi === "string" && item.vi.trim().length > 0 && item.vi.length <= 500 && typeof item.en === "string" && item.en.trim().length > 0 && item.en.length <= 500 && typeof item.explanation === "string" && item.explanation.length <= 1000
    ).slice(0, 50).filter((item, index, all) => all.findIndex(other => other.id === item.id) === index) : [];
    const customIds = new Set(customSentences.map(item => item.id));
    const validIds = (input: unknown) =>
      Array.isArray(input)
        ? [
            ...new Set(
              input.filter(
                (id): id is string =>
                  typeof id === "string" && sentenceById.has(id),
              ),
            ),
          ]
        : [];
    const drafts: Record<string, SentenceDraft> = {};
    if (value.drafts && typeof value.drafts === "object") {
      for (const [id, text] of Object.entries(value.drafts)) {
        if (!sentenceById.has(id) && !customIds.has(id)) continue;
        if (typeof text === "string") drafts[id] = text.slice(0, 2000);
        else if (
          Array.isArray(text) &&
          text.every((word) => typeof word === "string")
        ) {
          drafts[id] = text.slice(0, 100).map((word) => word.slice(0, 2000));
        }
      }
    }
    const positions: Record<string, number> = {};
    if (value.positions && typeof value.positions === "object") {
      for (const item of lessons) {
        const index = (value.positions as Record<string, unknown>)[item.id];
        if (
          typeof index === "number" &&
          Number.isInteger(index) &&
          index >= 0 &&
          index < item.sentences.length
        )
          positions[item.id] = index;
      }
    }
    return {
        customSentences,
        customCompleted: Array.isArray(value.customCompleted) ? [...new Set(value.customCompleted.filter((id): id is string => typeof id === "string" && customIds.has(id)))] : [],
        saved: validIds(value.saved),
        completed: validIds(value.completed),
        drafts,
        positions,
        days: Array.isArray(value.days)
          ? [
              ...new Set(
                value.days.filter(
                  (day): day is string =>
                    typeof day === "string" && /^\d{4}-\d{2}-\d{2}$/.test(day),
                ),
              ),
            ]
          : [],
        sound: typeof value.sound === "boolean" ? value.sound : true,
        lastLesson:
          typeof value.lastLesson === "string" &&
          lessons.some((item) => item.id === value.lastLesson)
            ? value.lastLesson
            : null,
    };
}
