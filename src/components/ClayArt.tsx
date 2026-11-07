import {
  BookOpen,
  Coffee,
  Globe2,
  Hand,
  Heart,
  House,
  Lightbulb,
  MapPin,
  Music2,
  Plane,
  Sun,
  BriefcaseBusiness,
} from "lucide-react";
import type { LessonIcon } from "../data/lessons";

export const lessonIcons = {
  hello: Hand,
  sun: Sun,
  home: House,
  coffee: Coffee,
  map: MapPin,
  music: Music2,
  plane: Plane,
  work: BriefcaseBusiness,
  heart: Heart,
  globe: Globe2,
  idea: Lightbulb,
  book: BookOpen,
};

export function ClayIcon({ kind, color }: { kind: LessonIcon; color: string }) {
  const Icon = lessonIcons[kind];
  return (
    <div className={`clay-icon ${color}`} aria-hidden="true">
      <div className="clay-icon-face">
        <Icon strokeWidth={1.8} />
      </div>
    </div>
  );
}

export function StudyArt({ small = false }: { small?: boolean }) {
  return (
    <div className={`study-art ${small ? "small" : ""}`} aria-hidden="true">
      <div className="art-orbit orbit-one" />
      <div className="art-orbit orbit-two" />
      <span className="art-spark spark-one">✦</span>
      <span className="art-spark spark-two">✦</span>
      <div className="book-shadow" />
      <div className="floating-book">
        <div className="book-back" />
        <div className="book-pages">
          <i />
          <i />
          <i />
        </div>
        <div className="book-front">
          <span className="book-label">a little every day</span>
          <span className="book-hello">
            Hello,
            <br />
            world<span>.</span>
          </span>
          <span className="book-line" />
          <span className="book-brand">
            hihi english <span>↗</span>
          </span>
        </div>
        <div className="book-spine" />
        <div className="book-ribbon" />
      </div>
      <div className="floating-key key-a">
        A<span>+</span>
      </div>
      <div className="floating-key key-chat">
        <span />
        <span />
        <span />
      </div>
      <div className="smile-ball">
        <i />
        <i />
        <b />
      </div>
      <div className="art-pebble" />
    </div>
  );
}
