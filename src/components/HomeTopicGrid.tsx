import type { CSSProperties } from "react";
import type { LucideIcon } from "lucide-react";
import {
  BookOpen, Briefcase, Check, Clock, Cloud, Coffee, Compass, Crown, Globe, Heart, House, Lightbulb,
  MapPin, MessageCircle, Pencil, Shapes, Shirt, ShoppingBag, Smile, Sun, ThumbsUp, Trophy, Users,
} from "lucide-react";
import type { Level } from "../data/lessons";
import { LEVEL_COLORS } from "./HomeLevelJourney";

export type TopicSummary = {
  number: number;
  name: string;
  lessonCount: number;
  percent: number;
  locked: boolean;
};

type Props = {
  level: Level;
  topics: TopicSummary[];
  currentTopic: number | null;
  onOpen: (topicNumber: number) => void;
};

// Icons follow the A1 topic order; other levels reuse a neutral rotation.
const A1_ICONS: (LucideIcon | "Aa")[] = [
  MessageCircle, "Aa", Clock, Users, Smile, Pencil, Shapes, Heart, Shirt, Coffee,
  House, BookOpen, Briefcase, Sun, Trophy, Cloud, MapPin, ShoppingBag, Compass, ThumbsUp,
];
const GENERIC_ICONS: LucideIcon[] = [
  MessageCircle, Lightbulb, Users, BookOpen, Globe, House, Heart, Clock, ShoppingBag, Briefcase,
  MessageCircle, Compass, Lightbulb, Sun, Cloud, Smile, BookOpen, Globe, ThumbsUp, Pencil,
];
const TILE_COLORS = [
  { bg: "#e2f4ea", edge: "#b9e0ca", fg: "#1f8a62" },
  { bg: "#fde9da", edge: "#f3cdb0", fg: "#c0652c" },
  { bg: "#ebe6fb", edge: "#d3c9f4", fg: "#6a53cf" },
  { bg: "#fff1c9", edge: "#f1dc95", fg: "#a87807" },
  { bg: "#e1eefc", edge: "#bfd6f2", fg: "#2f6fbf" },
];

export function HomeTopicGrid({ level, topics, currentTopic, onOpen }: Props) {
  const icons = level === "A1" ? A1_ICONS : GENERIC_ICONS;
  return (
    <div className="h3d-topics" role="group" aria-label={`Chủ đề cấp độ ${level}`}
      style={{ "--lv": LEVEL_COLORS[level].color, "--lv-d": LEVEL_COLORS[level].deep } as CSSProperties}>
      {topics.map((topic, index) => {
        const Icon = icons[(topic.number - 1) % icons.length] ?? MessageCircle;
        const tile = TILE_COLORS[(topic.number - 1) % TILE_COLORS.length];
        const done = topic.percent >= 100;
        const isCurrent = !done && topic.number === currentTopic;
        return (
          <button key={topic.number} type="button"
            className={`h3d-topic ${isCurrent ? "is-current" : ""}`}
            style={{ "--d": `${index * 0.03}s` } as CSSProperties}
            onClick={() => onOpen(topic.number)}>
            <span className="h3d-topic-tile" aria-hidden="true"
              style={{ background: `linear-gradient(150deg, #fff, ${tile.bg} 70%)`, color: tile.fg, boxShadow: `0 4px 0 ${tile.edge}` }}>
              {Icon === "Aa" ? <b>Aa</b> : <Icon size={25} strokeWidth={2.1} />}
            </span>
            {topic.locked
              ? <span className="h3d-badge is-pro topic-pro-badge"><Crown size={12} fill="currentColor" aria-hidden="true" /> Pro</span>
              : done
                ? <span className="h3d-badge is-done"><Check size={13} strokeWidth={3} aria-hidden="true" /> Hoàn thành</span>
                : isCurrent && <span className="h3d-badge is-now">Đang học</span>}
            <span className="h3d-topic-num">CHỦ ĐỀ {String(topic.number).padStart(2, "0")}</span>
            <strong>{topic.name}</strong>
            <span className="h3d-topic-meta">
              <span>{topic.lessonCount} bài</span>
              <span className="h3d-topic-bar" aria-hidden="true"><i style={{ width: `${topic.percent}%` }} /></span>
              <span>{topic.percent}%</span>
            </span>
          </button>
        );
      })}
    </div>
  );
}
