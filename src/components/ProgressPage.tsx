import { useEffect, useRef, useState } from "react";
import type { CSSProperties } from "react";
import { ArrowRight, BookOpen, Check, ChevronRight, Flame, Sparkle, Star, Trophy } from "lucide-react";
import type { Level } from "../data/lessons";
import { localDateKey } from "../lib/practice";
import { LEVEL_COLORS } from "./HomeLevelJourney";
import { Slab3D } from "./Slab3D";
import { useSceneParallax } from "./useSceneParallax";
import "./progress-page.css";

type LevelProgress = {
  id: Level;
  name: string;
  completed: number;
  total: number;
};

type Props = {
  completedSentences: number;
  completedLessons: number;
  totalLessons: number;
  streak: number;
  days: string[];
  levels: LevelProgress[];
  currentLevel: Level;
  hasStarted: boolean;
  onSelectLevel: (level: Level) => void;
  onContinue: () => void;
};

const HEATMAP_DAYS = 84;
const SCENE_PARALLAX = { baseX: 14, baseY: -24, rangeX: 12, rangeY: 26 };
const format = (value: number) => value.toLocaleString("vi-VN");
const percentOf = (done: number, total: number) => total ? Math.min(100, Math.round(done / total * 100)) : 0;

function dayFromKey(key: string) {
  const [year, month, day] = key.split("-").map(Number);
  return new Date(year, month - 1, day, 12);
}

/** Longest run of consecutive study days ever recorded. */
function longestStreak(days: string[]) {
  const sorted = [...new Set(days)].sort();
  let best = 0;
  let run = 0;
  let previous: Date | null = null;
  for (const key of sorted) {
    const date = dayFromKey(key);
    run = previous && Math.round((date.getTime() - previous.getTime()) / 86_400_000) === 1 ? run + 1 : 1;
    best = Math.max(best, run);
    previous = date;
  }
  return best;
}

/** Counts from 0 to `target` once, easing out; instant when reduced motion is requested. */
function useCountUp(target: number) {
  const [value, setValue] = useState(target);
  useEffect(() => {
    if (window.matchMedia("(prefers-reduced-motion: reduce)").matches || target === 0) { setValue(target); return; }
    let frame = 0;
    const start = performance.now();
    const step = (now: number) => {
      const progress = Math.min(1, (now - start) / 1100);
      setValue(Math.round(target * (1 - Math.pow(1 - progress, 3))));
      if (progress < 1) frame = requestAnimationFrame(step);
    };
    frame = requestAnimationFrame(step);
    return () => cancelAnimationFrame(frame);
  }, [target]);
  return value;
}

function CountUp({ value }: { value: number }) {
  return <>{format(useCountUp(value))}</>;
}

export function ProgressPage({ completedSentences, completedLessons, totalLessons, streak, days, levels, currentLevel, hasStarted, onSelectLevel, onContinue }: Props) {
  const heroRef = useRef<HTMLElement>(null);
  const rigRef = useRef<HTMLDivElement>(null);
  useSceneParallax(heroRef, rigRef, SCENE_PARALLAX);

  const totalSentences = levels.reduce((sum, item) => sum + item.total, 0);
  const overallPercent = percentOf(completedSentences, totalSentences);
  const current = levels.find(item => item.id === currentLevel) ?? levels[0];
  const remaining = Math.max(0, current.total - current.completed);
  const allDone = levels.every(item => item.total > 0 && item.completed >= item.total);

  // Last 12 weeks, oldest first; today is the final cell.
  const studied = new Set(days);
  const today = new Date();
  const heatmap = Array.from({ length: HEATMAP_DAYS }, (_, index) => {
    const date = new Date(today.getFullYear(), today.getMonth(), today.getDate() - (HEATMAP_DAYS - 1 - index), 12);
    const key = localDateKey(date);
    return { key, studied: studied.has(key), label: date.toLocaleDateString("vi-VN") };
  });
  const studiedInWindow = heatmap.filter(cell => cell.studied).length;
  const best = longestStreak(days);

  const statistics = [
    { icon: <Check size={27} strokeWidth={3} />, value: completedSentences, label: "Câu đã viết đúng", note: `trên tổng ${format(totalSentences)} câu`, tone: "mint" },
    { icon: <BookOpen size={26} strokeWidth={2.2} />, value: completedLessons, label: "Bài đã hoàn thành", note: `trên tổng ${format(totalLessons)} bài`, tone: "book" },
    { icon: <Flame size={26} fill="currentColor" strokeWidth={1.7} />, value: streak, label: "Ngày học liên tiếp", note: streak ? "Học hôm nay để giữ chuỗi" : "Học một câu để bắt đầu chuỗi", tone: "fire" },
  ];

  return (
    <div className="progress-page pr-page page-enter">
      <header ref={heroRef} className="pr-hero">
        <div className="pr-hero-copy">
          <span className="pr-eyebrow">NHÌN LẠI ĐỂ TIẾN XA HƠN</span>
          <h1>
            <span className="h3d-w" style={{ animationDelay: ".1s" }}>Mỗi</span>{" "}
            <span className="h3d-w" style={{ animationDelay: ".19s" }}>bước</span>{" "}
            <span className="h3d-w" style={{ animationDelay: ".28s" }}>đều</span>{" "}
            <span className="h3d-w" style={{ animationDelay: ".37s" }}><span className="pr-highlight">đáng kể.</span></span>
          </h1>
          <p>Tiến bộ của bạn bắt đầu từ những điều nhỏ nhất. Mỗi câu đúng là một viên gạch xây lên đỉnh C2.</p>
          <div className="pr-overall">
            <span className="pr-ring" style={{ "--pr-p": overallPercent } as CSSProperties} aria-hidden="true"><span>{overallPercent}%</span></span>
            <span>
              <small>Toàn bộ lộ trình</small>
              <strong>{format(completedSentences)} / {format(totalSentences)} câu</strong>
              <em>{allDone ? "Bạn đã chinh phục cả lộ trình!" : `${hasStarted ? "Đang chinh phục" : "Bắt đầu từ"} ${current.id} · ${current.name}`}</em>
            </span>
          </div>
        </div>

        <div className="pr-scene" aria-hidden="true">
          <div className="h3d-ground pr-ground" />
          <span className="pr-cloud" />
          <span className="pr-cloud is-small" />
          <div className="pr-rig" ref={rigRef}>
            <div className="pr-base"><Slab3D depth={36} side="#cfe2d6" /></div>
            {levels.map((item, index) => {
              const { color, deep } = LEVEL_COLORS[item.id];
              const height = 70 + index * 44;
              const x = -268 + index * 92;
              const percent = percentOf(item.completed, item.total);
              return <div key={item.id} className="pr-tower"
                style={{ transform: `translate3d(${x}px, ${-20 - height}px, 0)`, "--h": `${height}px`, "--c": color, "--cd": deep, "--d": `${0.2 + index * 0.1}s` } as CSSProperties}>
                <div className="pr-tower-grow">
                  <Slab3D depth={44} side={color}>
                    <span className="pr-tower-fill" style={{ height: `${percent}%` }} />
                    <span className="pr-tower-pct">{percent}%</span>
                    <span className="pr-tower-tag">{item.id}</span>
                  </Slab3D>
                </div>
                {item.id === current.id && !allDone && <span className="pr-you"><span className="pr-you-bubble">Bạn ở đây</span><span className="pr-you-coin"><Star size={17} fill="currentColor" strokeWidth={0} /></span></span>}
                {index === levels.length - 1 && <span className="pr-flag"><i /><b /></span>}
              </div>;
            })}
            <span className="h3d-spark" style={{ left: -300, top: -260, width: 20, height: 20 }}><Sparkle fill="currentColor" strokeWidth={0} /></span>
            <span className="h3d-spark is-lilac" style={{ left: 250, top: -330, width: 24, height: 24, animationDelay: "-1.4s" }}><Sparkle fill="currentColor" strokeWidth={0} /></span>
          </div>
        </div>
      </header>

      <div className="pr-stats" aria-label="Thành quả học tập">
        {statistics.map((stat, index) => (
          <div className="stat-card pr-stat" key={stat.label} style={{ "--d": `${0.15 + index * 0.07}s` } as CSSProperties}>
            <span className={`pr-stat-icon is-${stat.tone}`} aria-hidden="true">{stat.icon}</span>
            <span className="pr-stat-copy"><strong><CountUp value={stat.value} /></strong><span>{stat.label}</span><small>{stat.note}</small></span>
          </div>
        ))}
      </div>

      <div className="pr-lower">
        <section className="pr-panel" style={{ "--d": ".3s" } as CSSProperties} aria-labelledby="progress-journey-title">
          <div className="pr-panel-head">
            <h2 id="progress-journey-title">Hành trình A1 → C2</h2>
            <p>Chọn một cấp độ để học tiếp</p>
          </div>
          <div className="pr-levels">
            {levels.map((item, index) => {
              const { color, deep } = LEVEL_COLORS[item.id];
              const percent = percentOf(item.completed, item.total);
              const isCurrent = item.id === current.id && hasStarted;
              return (
                <button className={`pr-level ${isCurrent ? "is-current" : ""}`} type="button" key={item.id}
                  style={{ "--c": color, "--cd": deep, "--d": `${0.35 + index * 0.05}s` } as CSSProperties}
                  onClick={() => onSelectLevel(item.id)}
                  aria-label={`Xem cấp độ ${item.id} ${item.name}, đã hoàn thành ${item.completed} trên ${item.total} câu`}>
                  <span className="pr-level-coin" aria-hidden="true">{item.id}</span>
                  <span className="pr-level-main" aria-hidden="true">
                    <span className="pr-level-name">{item.name}{isCurrent && <span className="pr-level-now">Đang học</span>}<em>{format(item.total)} câu</em></span>
                    <span className="pr-level-track"><i style={{ width: `${percent}%` }} /></span>
                  </span>
                  <span className="pr-level-count" aria-hidden="true"><b>{percent}%</b>{format(item.completed)}/{format(item.total)}</span>
                  <ChevronRight className="pr-level-chevron" size={20} aria-hidden="true" />
                </button>
              );
            })}
          </div>
        </section>

        <div className="pr-side">
          <section className="pr-panel" style={{ "--d": ".38s" } as CSSProperties} aria-labelledby="progress-calendar-title">
            <div className="pr-panel-head">
              <h2 id="progress-calendar-title">Lịch học 12 tuần</h2>
              <p>{studiedInWindow} ngày học{best > 1 ? ` · dài nhất ${best} ngày liền` : ""}</p>
            </div>
            <div className="pr-heat" role="img" aria-label={`Đã học ${studiedInWindow} trong ${HEATMAP_DAYS} ngày gần nhất`}>
              {heatmap.map((cell, index) => (
                <i key={cell.key} title={`${cell.label}${cell.studied ? " · có học" : ""}`}
                  className={`${cell.studied ? "is-on" : ""} ${index === HEATMAP_DAYS - 1 ? "is-today" : ""}`}
                  style={{ "--d": `${0.5 + index * 0.006}s` } as CSSProperties} />
              ))}
            </div>
            <div className="pr-heat-foot" aria-hidden="true"><span>12 tuần trước</span><span className="pr-legend"><i /> Chưa học <i className="is-on" /> Có học</span><span>Hôm nay</span></div>
          </section>

          <section className="pr-panel pr-milestone" style={{ "--d": ".46s" } as CSSProperties}>
            <span className="pr-trophy" aria-hidden="true"><Trophy size={32} /></span>
            <small>MỐC TIẾP THEO</small>
            {allDone ? <>
              <h3>Chinh phục cả lộ trình</h3>
              <p>Bạn đã hoàn thành mọi cấp độ. Ôn lại để giữ phong độ nhé!</p>
            </> : <>
              <h3>Hoàn thành cấp {current.id}</h3>
              <p>Còn <b>{format(remaining)} câu</b> nữa để chinh phục cấp {current.name}.</p>
            </>}
            <span className="pr-milestone-bar" aria-hidden="true"><i style={{ width: `${percentOf(current.completed, current.total)}%` }} /></span>
            <button type="button" className="pr-cta" onClick={onContinue}>
              {allDone ? "Ôn lại" : hasStarted ? `Học tiếp ${current.id}` : `Bắt đầu ${current.id}`}
              <span className="pr-cta-arrow"><ArrowRight size={18} aria-hidden="true" /></span>
            </button>
          </section>
        </div>
      </div>
    </div>
  );
}
