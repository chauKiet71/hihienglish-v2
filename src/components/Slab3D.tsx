import type { CSSProperties, ReactNode } from "react";

type Props = {
  depth: number;
  side: string;
  className?: string;
  style?: CSSProperties;
  faceClassName?: string;
  faceStyle?: CSSProperties;
  children?: ReactNode;
};

/**
 * A rounded tile with real CSS 3D thickness: identical layers are stacked
 * behind the front face along the Z axis, so the edge shows when rotated.
 * Requires an ancestor with `perspective` to read as 3D.
 */
export function Slab3D({ depth, side, className = "", style, faceClassName = "", faceStyle, children }: Props) {
  const count = Math.max(5, Math.round(depth / 1.6));
  const layers = Array.from({ length: count }, (_, index) => count - index);
  return (
    <span className={`h3d-slab ${className}`} style={{ "--side": side, ...style } as CSSProperties}>
      {layers.map(step => (
        <i
          key={step}
          className={step === count ? "h3d-layer is-last" : "h3d-layer"}
          style={{
            transform: `translateZ(${(-depth * step / count).toFixed(2)}px)`,
            filter: `brightness(${(1 - 0.18 * step / count).toFixed(3)})`,
          }}
        />
      ))}
      <span className={`h3d-face ${faceClassName}`} style={faceStyle}>{children}</span>
    </span>
  );
}
