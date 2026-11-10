import type { CSSProperties, KeyboardEvent } from "react";
import type { Level } from "../data/lessons";
import { Slab3D } from "./Slab3D";

export type JourneyLevel = {
  id: Level;
  name: string;
  percent: number;
  lessonCount: number;
};

type Props = {
  levels: JourneyLevel[];
  selected: Level;
  learnerLevel: Level;
  onSelect: (level: Level) => void;
};

export const LEVEL_COLORS: Record<Level, { color: string; deep: string }> = {
  A1: { color: "#25a077", deep: "#157253" },
  A2: { color: "#8fae45", deep: "#62802a" },
  B1: { color: "#e0a232", deep: "#a97214" },
  B2: { color: "#d97447", deep: "#a44a26" },
  C1: { color: "#5f9878", deep: "#3c6c51" },
  C2: { color: "#62737a", deep: "#3f4d53" },
};

export function HomeLevelJourney({ levels, selected, learnerLevel, onSelect }: Props) {
  const selectedIndex = Math.max(0, levels.findIndex(item => item.id === selected));

  const onKeyDown = (event: KeyboardEvent<HTMLButtonElement>) => {
    if (!["ArrowLeft", "ArrowRight", "Home", "End"].includes(event.key)) return;
    event.preventDefault();
    const next = event.key === "Home"
      ? 0
      : event.key === "End"
        ? levels.length - 1
        : (selectedIndex + (event.key === "ArrowRight" ? 1 : -1) + levels.length) % levels.length;
    onSelect(levels[next].id);
    document.getElementById(`tab-${levels[next].id}`)?.focus();
  };

  return (
    <div className="h3d-journey-wrap" style={{ "--lv": LEVEL_COLORS[selected].color } as CSSProperties}>
      <div className="h3d-journey" role="tablist" aria-label="Cấp độ tiếng Anh">
        {levels.map((item, index) => {
          const { color, deep } = LEVEL_COLORS[item.id];
          const isSelected = item.id === selected;
          return (
            <button
              key={item.id}
              type="button"
              role="tab"
              id={`tab-${item.id}`}
              aria-controls="level-lessons"
              aria-selected={isSelected}
              aria-label={`${item.id} ${item.name}`}
              tabIndex={isSelected ? 0 : -1}
              className={`h3d-level ${isSelected ? "is-selected" : ""}`}
              style={{ "--c": color, "--cd": deep } as CSSProperties}
              onClick={() => onSelect(item.id)}
              onKeyDown={onKeyDown}
            >
              {item.id === learnerLevel && <span className="h3d-here" aria-hidden="true">Bạn đang ở đây</span>}
              <span className="h3d-stage" aria-hidden="true">
                <span className="h3d-coin-wrap" style={{ animationDelay: `${-index * 0.6}s` }}>
                  <Slab3D depth={9} side={deep} className="h3d-coin" faceClassName="level-emblem">{item.id}</Slab3D>
                </span>
                <span className="h3d-pedestal" />
              </span>
              <strong aria-hidden="true">{item.id}</strong>
              <small aria-hidden="true">{item.name}</small>
              <span className="h3d-level-bar" aria-hidden="true"><i style={{ width: `${item.percent}%` }} /></span>
              <span className="h3d-level-meta" aria-hidden="true">{item.percent}% · {item.lessonCount} bài</span>
            </button>
          );
        })}
      </div>
      <div className="h3d-track" aria-hidden="true" style={{ "--p": selectedIndex / Math.max(1, levels.length - 1) } as CSSProperties}>
        <span className="h3d-track-fill" />
        {levels.map((item, index) => (
          <span key={item.id} className="h3d-track-stop"
            style={{ left: `${(index / Math.max(1, levels.length - 1)) * 100}%`, "--c": LEVEL_COLORS[item.id].color } as CSSProperties} />
        ))}
        <span className="h3d-track-runner" />
      </div>
    </div>
  );
}
