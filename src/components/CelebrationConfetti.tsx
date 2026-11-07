import { useEffect, useRef, useState } from "react";
import type { RefObject } from "react";
import { createPortal } from "react-dom";

const COLORS = [
  "#17d98a",
  "#ff5057",
  "#ffdc35",
  "#793bc7",
  "#d83dcc",
  "#37316b",
  "#ff7845",
  "#43baff",
];
const DURATION = 2500;
const REDUCED_DURATION = 2000;
const PLAYBACK_RATE = 2;
const CONFETTI_SCALE = 1.3;
const ASPECT_RATIO = 4 / 3;

/** Animated side bursts in a transparent frame centered inside the writing card. */
export function CelebrationConfetti({
  anchorRef,
}: {
  anchorRef: RefObject<HTMLElement | null>;
}) {
  const [active, setActive] = useState(true);
  const [reducedMotion, setReducedMotion] = useState(
    () => window.matchMedia("(prefers-reduced-motion: reduce)").matches,
  );
  const canvasRef = useRef<HTMLCanvasElement>(null);

  useEffect(() => {
    if (!active) return;
    const canvas = canvasRef.current;
    const context = canvas?.getContext("2d");
    if (!canvas || !context) {
      setActive(false);
      return;
    }

    const anchor = anchorRef.current;
    if (!anchor) return;
    let width = 800;
    let height = 600;
    function resize() {
      if (!canvas || !context) return;
      const bounds = anchor!.getBoundingClientRect();
      width = Math.max(
        1,
        Math.min(800, bounds.width - 32, (bounds.height - 32) * ASPECT_RATIO),
      );
      height = width / ASPECT_RATIO;
      const scale = Math.min(window.devicePixelRatio || 1, 1.5);
      const pixelWidth = Math.round(width * scale);
      const pixelHeight = Math.round(height * scale);
      if (canvas.width !== pixelWidth) canvas.width = pixelWidth;
      if (canvas.height !== pixelHeight) canvas.height = pixelHeight;
      canvas.style.width = `${width}px`;
      canvas.style.height = `${height}px`;
      context.setTransform(scale, 0, 0, scale, 0, 0);
    }
    resize();
    const observer = new ResizeObserver(resize);
    observer.observe(anchor);

    const compact = width < 500;
    const count = reducedMotion ? (compact ? 28 : 40) : compact ? 48 : 72;
    const pieces = Array.from({ length: count }, (_, index) => {
      const left = index % 2 === 0;
      const shape = ["strip", "triangle", "circle"][index % 3];
      return {
        shape,
        side: left ? 1 : -1,
        x: left ? -0.025 : 1.025,
        y: (reducedMotion ? 0.53 : 0.58) + (Math.random() - 0.5) * 0.06,
        distance: 0.23 + Math.random() * 0.5,
        rise: -0.5 + Math.random() * 0.7,
        delay: (left ? 0 : reducedMotion ? 130 : 100) + Math.random() * 70,
        life: reducedMotion
          ? 1450 + Math.random() * 250
          : 1700 + Math.random() * 500,
        angle: Math.random() * Math.PI * 2,
        spin: (Math.random() - 0.5) * (reducedMotion ? 1.6 : 5),
        phase: Math.random() * Math.PI * 2,
        size:
          shape === "strip"
            ? 20 + Math.random() * 18
            : shape === "circle"
              ? 2.5 + Math.random() * 1.5
              : 12 + Math.random() * 5,
        thickness: 3 + Math.random() * 2,
        color: COLORS[index % COLORS.length],
      };
    });

    let frame = 0;
    const started = performance.now();
    const motion = window.matchMedia("(prefers-reduced-motion: reduce)");
    const onMotionChange = () => {
      if (motion.matches) setReducedMotion(true);
    };
    motion.addEventListener("change", onMotionChange);
    window.addEventListener("resize", resize);

    function drawStreamerFan(left: boolean, elapsed: number) {
      if (!context) return;
      const age = elapsed - (left ? 0 : reducedMotion ? 130 : 100);
      const duration = reducedMotion ? 480 : 360;
      if (age < 0 || age >= duration) return;
      const progress = age / duration;
      const travel = 1 - Math.exp(-age / (reducedMotion ? 210 : 130));
      const side = left ? 1 : -1;
      const distance = reducedMotion ? 0.15 : 0.24;
      const x = ((left ? -0.02 : 1.02) + side * distance * travel) * width;
      const y = ((reducedMotion ? 0.53 : 0.58) - 0.02 * travel) * height;
      const radius =
        Math.min(width * 0.17, height * 0.28) *
        (1 - progress) ** 1.2 *
        (reducedMotion ? 0.75 : 1) *
        CONFETTI_SCALE;
      const rays = reducedMotion ? 4 : 6;

      context.save();
      context.globalAlpha = (1 - progress) ** 0.8;
      context.strokeStyle = COLORS[0];
      context.lineCap = "round";
      context.lineWidth =
        Math.max(0.7, width / 800) * 7 * (1 - progress) * CONFETTI_SCALE;
      for (let ray = 0; ray < rays; ray++) {
        const angle = ((-65 + (ray * 130) / (rays - 1)) * Math.PI) / 180;
        context.beginPath();
        context.moveTo(
          x + side * Math.cos(angle) * radius * 0.4,
          y + Math.sin(angle) * radius * 0.4,
        );
        context.lineTo(
          x + side * Math.cos(angle) * radius,
          y + Math.sin(angle) * radius,
        );
        context.stroke();
      }
      context.restore();
    }

    function drawPiece(piece: (typeof pieces)[number], elapsed: number) {
      if (!context) return;
      const age = elapsed - piece.delay;
      if (age < 0 || age >= piece.life) return;
      const seconds = age / 1000;
      const progress = age / piece.life;
      const travel = 1 - Math.exp(-seconds / (reducedMotion ? 0.5 : 0.27));
      const fade = Math.min(age / 60, 1, (1 - progress) / 0.4);
      const x =
        (piece.x + piece.side * piece.distance * travel * (reducedMotion ? 0.8 : 1)) *
          width +
        Math.sin(seconds * 2.6 + piece.phase) * 4 * travel;
      const y =
        (piece.y +
          piece.rise * travel * (reducedMotion ? 0.65 : 1) +
          (reducedMotion ? 0.07 : 0.12) * seconds ** 2) *
        height;

      context.save();
      context.globalAlpha = Math.max(0, fade) * 0.95;
      context.translate(x, y);
      context.rotate(piece.angle + piece.spin * seconds);
      context.fillStyle = piece.color;
      const scale =
        Math.max(0.7, width / 800) *
        CONFETTI_SCALE *
        (reducedMotion ? 1 : 0.75 + 0.5 * Math.exp(-seconds * 2.4));
      const flutter = reducedMotion
        ? 1
        : 0.7 + Math.abs(Math.cos(seconds * 2.6 + piece.phase)) * 0.3;
      context.scale(scale, scale * flutter);
      context.beginPath();
      if (piece.shape === "strip") {
        context.roundRect(
          -piece.size / 2,
          -piece.thickness / 2,
          piece.size,
          piece.thickness,
          1,
        );
      } else if (piece.shape === "triangle") {
        context.moveTo(0, -piece.size * 0.6);
        context.lineTo(piece.size * 0.55, piece.size * 0.4);
        context.lineTo(-piece.size * 0.55, piece.size * 0.4);
        context.closePath();
      } else {
        context.arc(0, 0, piece.size, 0, Math.PI * 2);
      }
      context.fill();
      context.restore();
    }

    function draw(now: number) {
      if (!context) return;
      context.clearRect(0, 0, width, height);
      const elapsed = (now - started) * PLAYBACK_RATE;
      if (elapsed >= (reducedMotion ? REDUCED_DURATION : DURATION)) {
        setActive(false);
        return;
      }
      drawStreamerFan(true, elapsed);
      drawStreamerFan(false, elapsed);
      for (const piece of pieces) drawPiece(piece, elapsed);
      frame = requestAnimationFrame(draw);
    }

    frame = requestAnimationFrame(draw);
    return () => {
      cancelAnimationFrame(frame);
      motion.removeEventListener("change", onMotionChange);
      window.removeEventListener("resize", resize);
      observer.disconnect();
    };
  }, [active, reducedMotion, anchorRef]);

  return active && anchorRef.current
    ? createPortal(
        <canvas
          ref={canvasRef}
          className="celebration-confetti"
          data-motion={reducedMotion ? "reduced" : "full"}
          aria-hidden="true"
        />,
        anchorRef.current,
      )
    : null;
}
