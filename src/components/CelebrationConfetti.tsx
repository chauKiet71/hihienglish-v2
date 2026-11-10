import { useEffect, useRef, useState } from "react";
import type { RefObject } from "react";
import { createPortal } from "react-dom";

const COLORS = ["#2fa77a", "#ffc94d", "#f58f6c", "#8f7bea", "#5ec8ea", "#3bb489"];
const DURATION = 1400;
const REDUCED_DURATION = 1000;
/** Physics is tuned per 60 fps frame; scale it by real frame time so speed is device-independent. */
const FRAME_MS = 1000 / 60;

type Piece = {
  x: number;
  y: number;
  vx: number;
  vy: number;
  size: number;
  length: number;
  rotation: number;
  spin: number;
  color: string;
  shape: number;
};

/**
 * Paper confetti launched from both side edges of the writing card, falling under gravity
 * and fading out. The canvas covers the whole card and is removed when the burst ends.
 */
export function CelebrationConfetti({
  anchorRef,
}: {
  anchorRef: RefObject<HTMLElement | null>;
}) {
  const [active, setActive] = useState(true);
  const [reducedMotion] = useState(
    () => window.matchMedia("(prefers-reduced-motion: reduce)").matches,
  );
  const canvasRef = useRef<HTMLCanvasElement>(null);

  useEffect(() => {
    if (!active) return;
    const canvas = canvasRef.current;
    const context = canvas?.getContext("2d");
    const anchor = anchorRef.current;
    if (!canvas || !context || !anchor) {
      setActive(false);
      return;
    }

    let width = 1;
    let height = 1;
    function resize() {
      if (!canvas || !context || !anchor) return;
      width = Math.max(1, anchor.clientWidth);
      height = Math.max(1, anchor.clientHeight);
      const ratio = Math.min(window.devicePixelRatio || 1, 1.5);
      canvas.width = Math.round(width * ratio);
      canvas.height = Math.round(height * ratio);
      canvas.style.width = `${width}px`;
      canvas.style.height = `${height}px`;
      context.setTransform(ratio, 0, 0, ratio, 0, 0);
    }
    resize();
    const observer = new ResizeObserver(resize);
    observer.observe(anchor);

    const compact = width < 500;
    const count = reducedMotion ? 28 : compact ? 48 : 64;
    const pieces: Piece[] = Array.from({ length: count }, (_, index) => {
      const fromLeft = index % 2 === 0;
      return {
        x: fromLeft ? -10 : width + 10,
        y: height * (0.35 + Math.random() * 0.3),
        vx: (fromLeft ? 1 : -1) * (4 + Math.random() * 6) * (reducedMotion ? 0.6 : 1) * (compact ? 0.8 : 1),
        vy: -6 - Math.random() * 6,
        size: 6 + Math.random() * 6,
        length: 10 + Math.random() * 8,
        rotation: Math.random() * 6,
        spin: (Math.random() - 0.5) * (reducedMotion ? 0.15 : 0.4),
        color: COLORS[index % COLORS.length],
        shape: index % 4,
      };
    });

    const duration = reducedMotion ? REDUCED_DURATION : DURATION;
    const started = performance.now();
    let last = started;
    let frame = 0;
    function draw(now: number) {
      if (!context) return;
      const t = (now - started) / duration;
      const step = Math.min(3, (now - last) / FRAME_MS);
      last = now;
      context.clearRect(0, 0, width, height);
      if (t >= 1) {
        setActive(false);
        return;
      }
      context.globalAlpha = Math.max(0, 1 - t * t);
      for (const piece of pieces) {
        piece.vx *= Math.pow(0.985, step);
        piece.vy += 0.22 * step;
        piece.x += piece.vx * step;
        piece.y += piece.vy * step;
        piece.rotation += piece.spin * step;
        context.save();
        context.translate(piece.x, piece.y);
        context.rotate(piece.rotation);
        context.fillStyle = piece.color;
        if (piece.shape === 0) {
          context.beginPath();
          context.arc(0, 0, piece.size / 2, 0, Math.PI * 2);
          context.fill();
        } else if (piece.shape === 1) {
          context.beginPath();
          context.moveTo(0, -piece.size / 2);
          context.lineTo(piece.size / 2, piece.size / 2);
          context.lineTo(-piece.size / 2, piece.size / 2);
          context.fill();
        } else {
          context.fillRect(-piece.size / 2, -piece.length / 2, piece.size, piece.length * 0.45);
        }
        context.restore();
      }
      frame = requestAnimationFrame(draw);
    }
    frame = requestAnimationFrame(draw);

    return () => {
      cancelAnimationFrame(frame);
      observer.disconnect();
    };
  }, [active, reducedMotion, anchorRef]);

  return active && anchorRef.current
    ? createPortal(
        <canvas
          ref={canvasRef}
          className="celebration-confetti"
          data-motion={reducedMotion ? "reduced" : "full"}
          style={{ left: 0, top: 0, transform: "none" }}
          aria-hidden="true"
        />,
        anchorRef.current,
      )
    : null;
}
