import { useEffect } from "react";
import type { RefObject } from "react";

type Options = { baseX: number; baseY: number; rangeX: number; rangeY: number };

/**
 * Tilts a 3D rig toward the mouse while hovering `areaRef`, and sways it slowly otherwise.
 * Writes `--h3d-rx` / `--h3d-ry` on the rig. Paused off screen; disabled for reduced motion.
 */
export function useSceneParallax(
  areaRef: RefObject<HTMLElement | null>,
  rigRef: RefObject<HTMLElement | null>,
  { baseX, baseY, rangeX, rangeY }: Options,
) {
  useEffect(() => {
    const area = areaRef.current;
    const rig = rigRef.current;
    if (!area || !rig || window.matchMedia("(prefers-reduced-motion: reduce)").matches) return;
    const target = { x: 0, y: 0 };
    const current = { x: 0, y: 0 };
    let hovering = false;
    let visible = true;
    let frame = 0;
    const onMove = (event: PointerEvent) => {
      if (event.pointerType !== "mouse") return;
      const box = area.getBoundingClientRect();
      target.x = (event.clientX - box.left) / box.width - 0.5;
      target.y = (event.clientY - box.top) / box.height - 0.5;
      hovering = true;
    };
    const onLeave = () => { hovering = false; };
    const tick = (time: number) => {
      if (!hovering) {
        target.x = Math.sin(time / 2600) * 0.22;
        target.y = Math.cos(time / 3400) * 0.14;
      }
      current.x += (target.x - current.x) * 0.06;
      current.y += (target.y - current.y) * 0.06;
      rig.style.setProperty("--h3d-ry", `${(baseY + current.x * rangeY).toFixed(2)}deg`);
      rig.style.setProperty("--h3d-rx", `${(baseX - current.y * rangeX).toFixed(2)}deg`);
      frame = visible ? requestAnimationFrame(tick) : 0;
    };
    const observer = new IntersectionObserver(([entry]) => {
      visible = entry.isIntersecting;
      if (visible && !frame) frame = requestAnimationFrame(tick);
    });
    observer.observe(area);
    area.addEventListener("pointermove", onMove);
    area.addEventListener("pointerleave", onLeave);
    frame = requestAnimationFrame(tick);
    return () => {
      cancelAnimationFrame(frame);
      observer.disconnect();
      area.removeEventListener("pointermove", onMove);
      area.removeEventListener("pointerleave", onLeave);
    };
  }, [areaRef, rigRef, baseX, baseY, rangeX, rangeY]);
}
