import { a1Content } from "./a1-content.ts";
import { a2Content } from "./a2-content.ts";
import { b1Content } from "./b1-content.ts";
import { b2Content } from "./b2-content.ts";
import { c1Content } from "./c1-content.ts";
import { c2Content } from "./c2-content.ts";

export type Level = "A1" | "A2" | "B1" | "B2" | "C1" | "C2";
export type LessonIcon =
  | "hello"
  | "sun"
  | "home"
  | "coffee"
  | "map"
  | "music"
  | "plane"
  | "work"
  | "heart"
  | "globe"
  | "idea"
  | "book";
export interface Sentence {
  id: string;
  vi: string;
  en: string;
  explanation: string;
}
export interface Lesson {
  id: string;
  level: Level;
  topicNumber?: number;
  topic?: string;
  lessonNumber?: number;
  title: string;
  subtitle: string;
  icon: LessonIcon;
  color: string;
  grammar: string;
  sentences: Sentence[];
}
export const levels: { id: Level; name: string; description: string }[] = [
  {
    id: "A1",
    name: "Khởi đầu",
    description: "Những câu đầu tiên, những bước tiến nhỏ.",
  },
  {
    id: "A2",
    name: "Cơ bản",
    description: "Tự tin hơn trong những cuộc trò chuyện hằng ngày.",
  },
  {
    id: "B1",
    name: "Trung cấp",
    description: "Kể câu chuyện và bày tỏ suy nghĩ của riêng bạn.",
  },
  {
    id: "B2",
    name: "Trên trung cấp",
    description: "Diễn đạt rõ ràng, kết nối những ý tưởng phức tạp.",
  },
  {
    id: "C1",
    name: "Nâng cao",
    description: "Linh hoạt với ngôn ngữ, chính xác trong diễn đạt.",
  },
  {
    id: "C2",
    name: "Thành thạo",
    description: "Khám phá sắc thái và chiều sâu của tiếng Anh.",
  },
];

const topicIcons: LessonIcon[] = ["hello", "book", "sun", "home", "heart", "coffee", "idea"];
const topicColors = ["mint", "butter", "sky", "peach", "lilac"];
const jsonLessons: Lesson[] = [...a1Content, ...a2Content, ...b1Content, ...b2Content, ...c1Content, ...c2Content].map(item => ({
  id: item.id,
  level: item.level as Level,
  topicNumber: item.topicNumber,
  topic: item.topic,
  lessonNumber: item.lessonNumber,
  title: item.title,
  subtitle: `Chủ đề ${String(item.topicNumber).padStart(2, "0")} · ${item.topic}`,
  icon: topicIcons[(item.topicNumber - 1) % topicIcons.length],
  color: topicColors[(item.topicNumber - 1) % topicColors.length],
  grammar: "",
  sentences: item.sentences,
}));
export const lessons: Lesson[] = jsonLessons;

export const allSentences = lessons.flatMap((item) => item.sentences);
export const sentenceById = new Map(
  allSentences.map((sentence) => [sentence.id, sentence]),
);
export const lessonBySentenceId = new Map(
  lessons.flatMap(item => item.sentences.map(sentence => [sentence.id, item] as const)),
);
