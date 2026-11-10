import { useEffect, useRef } from "react";
import type { CSSProperties } from "react";
import { ArrowRight, Check, Sparkle, Star, Target, Volume2 } from "lucide-react";
import { Slab3D } from "./Slab3D";
import { useSceneParallax } from "./useSceneParallax";

const HERO_PARALLAX = { baseX: 10, baseY: -18, rangeX: 18, rangeY: 30 };

export type HeroResume = {
  label: string;
  title: string;
  detail: string;
  percent: number;
};

type Props = {
  ctaLabel: string;
  onStart: () => void;
  resume: HeroResume;
};

const DEMO_WORDS = ["I", "am", "a", "student."];
const CYCLE_MS = 7600;
const CONFETTI_COLORS = ["#2fa77a", "#ffc94d", "#f58f6c", "#8f7bea", "#5ec8ea", "#3bb489"];
const CONFETTI = Array.from({ length: 16 }, (_, index) => {
  const angle = (index / 16) * Math.PI * 2;
  const distance = 72 + ((index * 37) % 56);
  return {
    color: CONFETTI_COLORS[index % CONFETTI_COLORS.length],
    round: index % 3 === 0,
    dx: Math.cos(angle) * distance,
    dy: Math.sin(angle) * distance * 0.7 - 30,
    spin: 180 + index * 24,
  };
});

/** Offsets (0–1) inside one demo cycle at which each word starts and finishes typing. */
const wordWindow = (index: number) => {
  const start = 0.06 + index * 0.13;
  return { start, end: start + 0.1 };
};
const ALL_TYPED = wordWindow(DEMO_WORDS.length - 1).end;

function prefersReducedMotion() {
  return typeof window !== "undefined" && window.matchMedia("(prefers-reduced-motion: reduce)").matches;
}

export function HomeHero3D({ ctaLabel, onStart, resume }: Props) {
  const heroRef = useRef<HTMLElement>(null);
  const rigRef = useRef<HTMLDivElement>(null);
  const boardRef = useRef<HTMLDivElement>(null);
  const toastRef = useRef<HTMLSpanElement>(null);
  const checkRef = useRef<HTMLSpanElement>(null);
  const confettiRef = useRef<HTMLSpanElement>(null);

  useSceneParallax(heroRef, rigRef, HERO_PARALLAX);

  // Looping typing demo on the lesson board, ending in an XP toast and confetti.
  useEffect(() => {
    const board = boardRef.current;
    if (!board || prefersReducedMotion() || typeof board.animate !== "function") return;
    const options: KeyframeAnimationOptions = { duration: CYCLE_MS, iterations: Infinity };
    const animations: Animation[] = [];
    board.querySelectorAll<HTMLElement>(".h3d-cell").forEach((cell, index) => {
      const { start, end } = wordWindow(index);
      const text = cell.querySelector("b");
      const fill = cell.querySelector<HTMLElement>(".h3d-cell-bar i");
      if (!text || !fill) return;
      const steps = text.textContent?.length ?? 1;
      animations.push(text.animate([
        { clipPath: "inset(0 100% 0 0)", offset: 0 },
        { clipPath: "inset(0 100% 0 0)", offset: start, easing: `steps(${steps}, end)` },
        { clipPath: "inset(0 0% 0 0)", offset: end },
        { clipPath: "inset(0 0% 0 0)", offset: 0.9 },
        { clipPath: "inset(0 100% 0 0)", offset: 0.95 },
        { clipPath: "inset(0 100% 0 0)", offset: 1 },
      ], options));
      animations.push(fill.animate([
        { transform: "scaleX(0)", offset: 0 },
        { transform: "scaleX(0)", offset: start, easing: "cubic-bezier(.2,.8,.2,1)" },
        { transform: "scaleX(1)", offset: end },
        { transform: "scaleX(1)", offset: 0.9 },
        { transform: "scaleX(0)", offset: 0.95 },
        { transform: "scaleX(0)", offset: 1 },
      ], options));
      const idle = { borderColor: "#cfe6d8", backgroundColor: "#ffffff", boxShadow: "0 4px 0 #e2efe7" };
      const done = { borderColor: "#2f9e75", backgroundColor: "#e5f6ec", boxShadow: "0 4px 0 #9fd6bb" };
      animations.push(cell.animate([
        { ...idle, offset: 0 },
        { ...idle, borderColor: "#7cc9a5", offset: start },
        { ...done, offset: end + 0.01 },
        { ...done, offset: 0.9 },
        { ...idle, offset: 0.95 },
        { ...idle, offset: 1 },
      ], options));
    });
    const pop = "cubic-bezier(.34,1.56,.64,1)";
    if (toastRef.current) animations.push(toastRef.current.animate([
      { transform: "translateY(30px) scale(0)", offset: 0 },
      { transform: "translateY(30px) scale(0)", offset: ALL_TYPED, easing: pop },
      { transform: "translateY(0) scale(1)", offset: ALL_TYPED + 0.07 },
      { transform: "translateY(-6px) scale(1)", offset: 0.86 },
      { transform: "translateY(-30px) scale(0)", offset: 0.93 },
      { transform: "translateY(30px) scale(0)", offset: 1 },
    ], options));
    if (checkRef.current) animations.push(checkRef.current.animate([
      { transform: "rotateY(0deg)", offset: 0 },
      { transform: "rotateY(0deg)", offset: ALL_TYPED, easing: pop },
      { transform: "rotateY(360deg) scale(1.15)", offset: ALL_TYPED + 0.08 },
      { transform: "rotateY(360deg) scale(1)", offset: ALL_TYPED + 0.12 },
      { transform: "rotateY(360deg)", offset: 1 },
    ], options));
    confettiRef.current?.querySelectorAll<HTMLElement>("i").forEach((piece, index) => {
      const { dx, dy, spin } = CONFETTI[index];
      animations.push(piece.animate([
        { opacity: 0, transform: "translate(0,0) rotate(0deg)", offset: 0 },
        { opacity: 0, transform: "translate(0,0) rotate(0deg)", offset: ALL_TYPED + 0.02 },
        { opacity: 1, transform: `translate(${dx * 0.7}px, ${dy * 0.7}px) rotate(${spin}deg)`, offset: ALL_TYPED + 0.08, easing: "ease-in" },
        { opacity: 0, transform: `translate(${dx}px, ${dy + 90}px) rotate(${spin + 240}deg)`, offset: ALL_TYPED + 0.25 },
        { opacity: 0, transform: `translate(${dx}px, ${dy + 90}px) rotate(${spin + 240}deg)`, offset: 1 },
      ], options));
    });
    return () => animations.forEach(animation => animation.cancel());
  }, []);

  return (
    <section ref={heroRef} className="hero h3d-hero" aria-label="Bắt đầu học">
      <div className="h3d-copy">
        <span className="h3d-eyebrow"><Target size={15} aria-hidden="true" /> Nhỏ mỗi ngày, lớn tương lai</span>
        <h2 className="h3d-title">
          <span className="h3d-line"><span className="h3d-w">Mở</span> <span className="h3d-w">một</span> <span className="h3d-w">bài</span> <span className="h3d-w">học.</span></span>
          <span className="h3d-line"><span className="h3d-w">Mở</span> <span className="h3d-w">thêm</span> <span className="h3d-w">một</span> <span className="h3d-w"><span className="h3d-highlight">khả năng.</span></span></span>
        </h2>
        <p className="h3d-lead">Từ “Hello” đầu tiên đến những ý tưởng lớn. Dịch từng câu, gõ từng từ, thấy mình tiến bộ mỗi ngày.</p>
        <button type="button" className="h3d-cta" onClick={onStart}>
          {ctaLabel}
          <span className="h3d-cta-arrow"><ArrowRight size={19} aria-hidden="true" /></span>
        </button>
        <div className="h3d-resume">
          <span className="h3d-ring" style={{ "--p": resume.percent } as CSSProperties} aria-hidden="true">
            <span>{resume.percent}%</span>
          </span>
          <span className="h3d-resume-copy">
            <small>{resume.label}</small>
            <strong>{resume.title}</strong>
            <em>{resume.detail}</em>
          </span>
        </div>
      </div>

      <div className="h3d-scene" aria-hidden="true">
        <div className="h3d-ground" />
        <div className="h3d-rig" ref={rigRef}>
          <div className="h3d-orbit"><div className="h3d-orbit-spin"><span className="h3d-moon" /><span className="h3d-moon is-lilac" /></div></div>

          <div className="h3d-obj h3d-book is-butter" style={{ transform: "translate3d(-290px, 100px, -40px) rotateZ(-4deg)" }}>
            <div className="h3d-bob" style={{ "--dur": "7s", "--amp": "-6px" } as CSSProperties}><Slab3D depth={26} side="#d6a944" /></div>
          </div>
          <div className="h3d-obj h3d-book is-green" style={{ transform: "translate3d(-270px, 60px, -10px) rotateZ(3deg)" }}>
            <div className="h3d-bob" style={{ "--dur": "7s", "--amp": "-6px", "--delay": "-.4s" } as CSSProperties}><Slab3D depth={26} side="#156a4d" /></div>
          </div>

          <div className="h3d-obj h3d-board" style={{ transform: "translate3d(-200px, -134px, 0)" }}>
            <div className="h3d-bob" style={{ "--dur": "6.5s", "--amp": "-12px" } as CSSProperties}>
              <Slab3D depth={24} side="#bfe0cc">
                <div ref={boardRef} className="h3d-board-inner">
                  <div className="h3d-board-top"><i /><i /><i /><span className="h3d-tag">A1 · Chủ đề 01</span><span className="h3d-snd"><Volume2 size={15} /></span></div>
                  <div className="h3d-prompt-label">Dịch sang tiếng Anh</div>
                  <div className="h3d-prompt">Tôi là một học sinh.</div>
                  <div className="h3d-cells">
                    {DEMO_WORDS.map(word => <span key={word} className="h3d-cell"><b>{word}</b><span className="h3d-cell-bar"><i /></span></span>)}
                  </div>
                  <div className="h3d-board-foot"><span>Câu 9/20</span><span className="h3d-mini-track"><i /></span><span>45%</span></div>
                </div>
              </Slab3D>
            </div>
          </div>

          <div className="h3d-obj h3d-toast" style={{ transform: "translate3d(40px, -196px, 90px)" }}>
            <span ref={toastRef} className="h3d-toast-pop"><Slab3D depth={10} side="#e4a96a"><Star size={15} fill="currentColor" /> +10 XP</Slab3D></span>
            <span ref={confettiRef} className="h3d-confetti">
              {CONFETTI.map((piece, index) => <i key={index} className={piece.round ? "is-round" : ""} style={{ background: piece.color }} />)}
            </span>
          </div>

          <div className="h3d-obj h3d-key is-a" style={{ transform: "translate3d(-300px, -210px, 70px)" }}>
            <div className="h3d-bob" style={{ "--dur": "5.2s", "--amp": "-18px", "--rz0": "-8deg", "--rz1": "4deg" } as CSSProperties}><Slab3D depth={20} side="#e4b48a">A</Slab3D></div>
          </div>
          <div className="h3d-obj h3d-key is-star" style={{ transform: "translate3d(190px, -230px, 40px)" }}>
            <div className="h3d-bob" style={{ "--dur": "4.6s", "--amp": "-16px", "--rz0": "10deg", "--rz1": "-6deg", "--delay": "-1s" } as CSSProperties}><Slab3D depth={18} side="#d9a73a"><Star size={32} fill="currentColor" strokeWidth={0} /></Slab3D></div>
          </div>
          <div className="h3d-obj h3d-key is-lang" style={{ transform: "translate3d(205px, -30px, 120px)" }}>
            <div className="h3d-bob" style={{ "--dur": "5.8s", "--amp": "-14px", "--rz0": "6deg", "--rz1": "-8deg", "--delay": "-2s" } as CSSProperties}><Slab3D depth={18} side="#b5a6ec">文A</Slab3D></div>
          </div>
          <div className="h3d-obj h3d-key is-hi" style={{ transform: "translate3d(150px, 112px, 150px)" }}>
            <div className="h3d-bob" style={{ "--dur": "6.2s", "--amp": "-20px", "--rz0": "-6deg", "--rz1": "8deg", "--delay": "-3s" } as CSSProperties}><Slab3D depth={22} side="#1a6a4e">Hi</Slab3D></div>
          </div>
          <div className="h3d-obj h3d-bubble" style={{ transform: "translate3d(-150px, 160px, 130px)" }}>
            <div className="h3d-bob" style={{ "--dur": "5s", "--amp": "-12px", "--delay": "-1.6s" } as CSSProperties}><Slab3D depth={12} side="#d4e4da">Hello<span>!</span></Slab3D></div>
          </div>
          <div className="h3d-obj h3d-check" style={{ transform: "translate3d(176px, -150px, 160px)" }}>
            <div className="h3d-bob" style={{ "--dur": "4.2s", "--amp": "-10px", "--delay": "-.8s" } as CSSProperties}>
              <span ref={checkRef} className="h3d-check-spin"><Slab3D depth={10} side="#146a4d"><Check size={26} strokeWidth={3} /></Slab3D></span>
            </div>
          </div>

          <span className="h3d-spark" style={{ left: -330, top: -40, width: 22, height: 22 }}><Sparkle fill="currentColor" strokeWidth={0} /></span>
          <span className="h3d-spark is-lilac" style={{ left: 110, top: -270, width: 16, height: 16, animationDelay: "-1s" }}><Sparkle fill="currentColor" strokeWidth={0} /></span>
          <span className="h3d-spark" style={{ left: 236, top: 150, width: 26, height: 26, animationDelay: "-1.8s" }}><Sparkle fill="currentColor" strokeWidth={0} /></span>
          <span className="h3d-spark is-green" style={{ left: -40, top: 200, width: 14, height: 14, animationDelay: "-.5s" }}><Sparkle fill="currentColor" strokeWidth={0} /></span>
        </div>
      </div>
    </section>
  );
}
