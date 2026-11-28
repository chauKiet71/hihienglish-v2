import { useEffect, useLayoutEffect, useRef, useState } from "react";
import type { CSSProperties } from "react";
import { ArrowRight, Check, Clock, RotateCcw, Star, Trophy } from "lucide-react";
import { Slab3D } from "./Slab3D";
import "./lesson-summary-3d.css";
import { playLessonFanfare } from "../lib/audio";

type Props = {
  sentenceIds: string[];
  completed: Set<string>;
  lessonTitle: string;
  review: boolean;
  onRetry: (index: number) => void;
  onRestart: () => void;
  /** Label for the primary button: "Bài tiếp theo" when a next lesson exists. */
  nextLabel: string;
  nextTitle?: string;
  onExplore: () => void;
  /** Play the celebration fanfare when the summary appears (the "Âm thanh chúc mừng" setting). */
  sound?: boolean;
};

/** 3 stars for a perfect lesson, 2 from 60%, 1 once any sentence is right. */
export function starsFor(done: number, total: number) {
  if (!total || done === 0) return 0;
  if (done >= total) return 3;
  return done / total >= 0.6 ? 2 : 1;
}

function prefersReducedMotion() {
  return window.matchMedia("(prefers-reduced-motion: reduce)").matches;
}

/** Counts 0 → target once after a short delay (instant for reduced motion). */
function useCountUp(target: number, delay: number) {
  const [value, setValue] = useState(0);
  useEffect(() => {
    if (prefersReducedMotion()) { setValue(target); return; }
    let frame = 0;
    const start = performance.now() + delay;
    const step = (now: number) => {
      const progress = Math.max(0, Math.min(1, (now - start) / 1200));
      setValue(Math.round(target * (1 - Math.pow(1 - progress, 3))));
      if (progress < 1) frame = requestAnimationFrame(step);
    };
    frame = requestAnimationFrame(step);
    return () => cancelAnimationFrame(frame);
  }, [target, delay]);
  return value;
}

export function LessonSummary3D({ sentenceIds, completed, lessonTitle, review, onRetry, onRestart, nextLabel, nextTitle, onExplore, sound = true }: Props) {
  const total = sentenceIds.length;
  const done = sentenceIds.filter(id => completed.has(id)).length;
  const perfect = total > 0 && done === total;
  const percent = total ? Math.round(done / total * 100) : 0;
  const stars = starsFor(done, total);
  const shownPercent = useCountUp(percent, 800);
  const canvasRef = useRef<HTMLCanvasElement>(null);
  const wrapRef = useRef<HTMLDivElement>(null);
  const cardRef = useRef<HTMLElement>(null);

  // Shrink the whole card (never clip it) when its natural height is taller than the space on screen.
  useLayoutEffect(() => {
    const wrap = wrapRef.current;
    const card = cardRef.current;
    if (!wrap || !card) return;
    const fit = () => {
      const style = getComputedStyle(wrap);
      const available = wrap.clientHeight - parseFloat(style.paddingTop) - parseFloat(style.paddingBottom);
      const natural = card.offsetHeight + 10; // include the 3D bottom edge
      const scale = available > 0 ? Math.min(1, available / natural) : 1;
      card.style.setProperty("--fit", scale.toFixed(3));
    };
    fit();
    const observer = new ResizeObserver(fit);
    observer.observe(wrap);
    observer.observe(card);
    return () => observer.disconnect();
  }, []);

  const title = perfect ? "Bạn làm tốt lắm!" : done / Math.max(1, total) >= 0.6 ? "Gần trọn vẹn rồi!" : "Một chút nữa là trọn vẹn!";

  // Fanfare once when the summary appears, timed with the trophy reveal. The timer is cleared on
  // unmount, so a dev StrictMode double-mount still plays it only once.
  useEffect(() => {
    if (!sound) return;
    const kind = perfect ? "perfect" : stars >= 2 ? "good" : "partial";
    const timer = window.setTimeout(() => playLessonFanfare(kind), 380);
    return () => window.clearTimeout(timer);
    // eslint-disable-next-line react-hooks/exhaustive-deps -- play only on appearance, not when results change
  }, []);

  // One celebration burst from both sides of the screen; bigger for a perfect lesson.
  useEffect(() => {
    const canvas = canvasRef.current;
    const context = canvas?.getContext("2d");
    if (!canvas || !context || done === 0) return;
    const reduce = prefersReducedMotion();
    const ratio = window.devicePixelRatio || 1;
    const width = window.innerWidth;
    const height = window.innerHeight;
    canvas.width = width * ratio;
    canvas.height = height * ratio;
    context.setTransform(ratio, 0, 0, ratio, 0, 0);
    const colors = ["#2fa77a", "#ffc94d", "#f58f6c", "#8f7bea", "#5ec8ea", "#3bb489"];
    const count = reduce ? 30 : perfect ? 140 : 70;
    const pieces = Array.from({ length: count }, (_, index) => {
      const fromLeft = index % 2 === 0;
      return {
        x: fromLeft ? -10 : width + 10,
        y: height * (0.45 + Math.random() * 0.3),
        vx: (fromLeft ? 1 : -1) * (6 + Math.random() * 9) * (reduce ? 0.6 : 1),
        vy: -9 - Math.random() * 9,
        size: 7 + Math.random() * 6,
        length: 11 + Math.random() * 8,
        rotation: Math.random() * 6,
        spin: (Math.random() - 0.5) * 0.4,
        color: colors[index % colors.length],
        shape: index % 4,
      };
    });
    const duration = reduce ? 1000 : perfect ? 2600 : 1800;
    let frame = 0;
    const startAt = performance.now() + 450;
    const draw = (now: number) => {
      const t = Math.max(0, (now - startAt) / duration);
      context.clearRect(0, 0, width, height);
      if (now >= startAt) {
        for (const piece of pieces) {
          piece.vx *= 0.985;
          piece.vy += 0.25;
          piece.x += piece.vx;
          piece.y += piece.vy;
          piece.rotation += piece.spin;
          context.save();
          context.globalAlpha = Math.max(0, 1 - t * t);
          context.translate(piece.x, piece.y);
          context.rotate(piece.rotation);
          context.fillStyle = piece.color;
          if (piece.shape === 0) { context.beginPath(); context.arc(0, 0, piece.size / 2, 0, Math.PI * 2); context.fill(); }
          else if (piece.shape === 1) { context.beginPath(); context.moveTo(0, -piece.size / 2); context.lineTo(piece.size / 2, piece.size / 2); context.lineTo(-piece.size / 2, piece.size / 2); context.fill(); }
          else context.fillRect(-piece.size / 2, -piece.length / 2, piece.size, piece.length * 0.45);
          context.restore();
        }
      }
      if (t < 1) frame = requestAnimationFrame(draw);
      else context.clearRect(0, 0, width, height);
    };
    frame = requestAnimationFrame(draw);
    return () => cancelAnimationFrame(frame);
  }, [done, perfect]);

  return (
    <div ref={wrapRef} className="ls3d">
      <canvas ref={canvasRef} className="ls3d-confetti" aria-hidden="true" />
      <section ref={cardRef} className={`ls3d-card ${perfect ? "is-perfect" : ""}`} aria-labelledby="lesson-summary-title">
        <div className="ls3d-stage" aria-hidden="true">
          <span className="ls3d-rays" />
          <span className="ls3d-glow" />
          <span className="ls3d-pedestal" />
          <span className="ls3d-stars">
            {[0, 1, 2].map(index => (
              <span key={index} className={`ls3d-star ${index < stars ? "is-on" : ""}`} style={{ "--d": `${0.7 + index * 0.18}s` } as CSSProperties}>
                <Star fill="currentColor" strokeWidth={0} />
              </span>
            ))}
          </span>
          <span className="ls3d-rig">
            <span className="ls3d-trophy">
              <span className="ls3d-wobble">
                <Slab3D depth={24} side="#d99a17"><Trophy size={60} strokeWidth={1.7} /></Slab3D>
              </span>
            </span>
          </span>
        </div>

        <span className="ls3d-eyebrow">{perfect ? "TRỌN VẸN CẢ BÀI" : "THÊM MỘT BƯỚC TIẾN"}</span>
        <h1 id="lesson-summary-title">{title}</h1>
        <p className="ls3d-lead">
          Bạn đã viết đúng <strong>{done}/{total} câu</strong> {review ? "trong lượt ôn tập này" : `của bài “${lessonTitle}”`}.
        </p>

        <div className="ls3d-score">
          <span className="ls3d-ring" style={{ "--p": shownPercent } as CSSProperties} aria-hidden="true"><span>{shownPercent}%</span></span>
          <span className="ls3d-score-copy">
            <strong>{done}/{total} câu chính xác</strong>
            <small>{perfect ? "Không bỏ sót câu nào!" : `Còn ${total - done} câu để đạt 3 sao`}</small>
          </span>
          <span className="ls3d-chips" aria-hidden="true">
            <span className="ls3d-chip is-ok"><Check size={14} strokeWidth={3} />{done} đúng</span>
            <span className="ls3d-chip"><Clock size={14} strokeWidth={2.4} />{total - done} chờ bạn</span>
          </span>
        </div>

        <div className="ls3d-grid" role="group" aria-label="Các câu trong bài">
          {sentenceIds.map((id, index) => {
            const isDone = completed.has(id);
            return (
              <button key={id} type="button" className={`ls3d-key ${isDone ? "complete" : ""}`}
                style={{ "--d": `${0.75 + index * 0.025}s` } as CSSProperties}
                aria-label={`Luyện lại câu ${index + 1}${isDone ? ", đã hoàn thành" : ", chưa hoàn thành"}`}
                onClick={() => onRetry(index)}>
                {isDone ? <Check size={17} strokeWidth={3} /> : index + 1}
              </button>
            );
          })}
        </div>
        {!perfect && <p className="ls3d-hint">Các câu chưa viết đúng vẫn đang chờ bạn. Nhấn vào số câu để thử lại.</p>}

        <div className="ls3d-actions">
          <button type="button" className="ls3d-button" onClick={onRestart}><RotateCcw size={17} aria-hidden="true" />Luyện lại từ đầu</button>
          <button type="button" className="ls3d-button is-primary" onClick={onExplore}
            title={nextTitle} aria-label={nextTitle ? `${nextLabel}: ${nextTitle}` : undefined}>
            {nextLabel}<ArrowRight size={18} aria-hidden="true" />
          </button>
        </div>
      </section>
    </div>
  );
}
