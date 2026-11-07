import { useLayoutEffect } from "react";

/** Keep the page in place while the active overlay scrolls, including on touch devices. */
export function useOverlayScrollLock(locked: boolean) {
  useLayoutEffect(() => {
    if (!locked) return;

    const root = document.documentElement;
    const body = document.body;
    const scrollX = window.scrollX;
    const scrollY = window.scrollY;
    const previousRootOverflow = root.style.overflow;
    const previousBodyStyles = {
      position: body.style.position,
      top: body.style.top,
      left: body.style.left,
      width: body.style.width,
      overflow: body.style.overflow,
    };

    root.style.overflow = "hidden";
    Object.assign(body.style, {
      position: "fixed",
      top: `${-scrollY}px`,
      left: `${-scrollX}px`,
      width: "100%",
      overflow: "hidden",
    });

    return () => {
      root.style.overflow = previousRootOverflow;
      Object.assign(body.style, previousBodyStyles);
      window.scrollTo({ left: scrollX, top: scrollY, behavior: "instant" });
    };
  }, [locked]);
}
