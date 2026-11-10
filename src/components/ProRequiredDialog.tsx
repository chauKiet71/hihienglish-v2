import { useEffect, useRef, useState } from "react";
import type { CSSProperties, FocusEvent } from "react";
import { ArrowRight, Crown, Layers, LockKeyholeOpen, Sparkle, X, Zap } from "lucide-react";
import { Slab3D } from "./Slab3D";
import { useSceneParallax } from "./useSceneParallax";
import "./pro-required-dialog.css";

const CLOSE_MS = 220;
const STAGE_PARALLAX = { baseX: 10, baseY: -12, rangeX: 16, rangeY: 30 };
const BURST_COLORS = ["#ffc94d", "#2fa77a", "#f58f6c", "#8f7bea", "#5ec8ea", "#f2b52f"];
const BURST = Array.from({ length: 16 }, (_, index) => {
  const angle = (index / 16) * Math.PI * 2;
  const distance = 70 + (index * 29) % 50;
  return { color: BURST_COLORS[index % BURST_COLORS.length], round: index % 3 === 0, angle, distance, spin: 200 + index * 25 };
});

function prefersReducedMotion() {
  return window.matchMedia("(prefers-reduced-motion: reduce)").matches;
}

export function ProRequiredDialog({ onClose, onUpgrade }: { onClose: () => void; onUpgrade: () => void }) {
  const dialog = useRef<HTMLDialogElement>(null);
  const panel = useRef<HTMLDivElement>(null);
  const rig = useRef<HTMLDivElement>(null);
  const burst = useRef<HTMLSpanElement>(null);
  const upgradeButton = useRef<HTMLButtonElement>(null);
  const closing = useRef(false);
  const [unlocking, setUnlocking] = useState(false);
  useSceneParallax(panel, rig, STAGE_PARALLAX);

  useEffect(() => {
    const element = dialog.current;
    if (element && !element.open) element.showModal();
    upgradeButton.current?.focus();
  }, []);

  // Play the exit animation, then close the native dialog (which fires onClose).
  const requestClose = () => {
    const element = dialog.current;
    if (!element || closing.current) return;
    if (prefersReducedMotion()) { element.close(); return; }
    closing.current = true;
    element.classList.add("is-closing");
    window.setTimeout(() => element.close(), CLOSE_MS);
  };

  const unlock = () => {
    if (unlocking) return;
    setUnlocking(true);
    if (prefersReducedMotion()) return;
    burst.current?.querySelectorAll<HTMLElement>("i").forEach((piece, index) => {
      const { angle, distance, spin } = BURST[index];
      const x = Math.cos(angle) * distance;
      const y = Math.sin(angle) * distance * 0.6;
      piece.animate([
        { opacity: 1, transform: "translate(0, 0) rotate(0deg)" },
        { opacity: 1, transform: `translate(${x}px, ${y - 20}px) rotate(${spin}deg)`, offset: 0.55 },
        { opacity: 0, transform: `translate(${x * 1.1}px, ${y + 50}px) rotate(${spin + 220}deg)` },
      ], { duration: 1100, easing: "cubic-bezier(.2,.8,.2,1)" });
    });
  };
  // Keyboard focus opens the lock; the automatic focus after a mouse click does not.
  const onUpgradeFocus = (event: FocusEvent<HTMLButtonElement>) => {
    if (event.currentTarget.matches(":focus-visible")) unlock();
  };

  return <dialog ref={dialog} className="pro-required-dialog" aria-labelledby="pro-required-title" aria-describedby="pro-required-description"
    onClose={onClose}
    onCancel={event => { event.preventDefault(); requestClose(); }}
    onClick={event => {
      if (event.target !== event.currentTarget) return;
      const bounds = event.currentTarget.getBoundingClientRect();
      if (event.clientX < bounds.left || event.clientX > bounds.right || event.clientY < bounds.top || event.clientY > bounds.bottom) requestClose();
    }}>
    <div ref={panel} className={`pro-required-panel ${unlocking ? "is-unlocking" : ""}`}>
      <button type="button" className="pro-required-close" aria-label="Đóng thông báo Pro" onClick={requestClose}><X size={17} /></button>

      <div className="pro-required-stage" aria-hidden="true">
        <span className="pro-required-pedestal" />
        <div className="pro-required-rig" ref={rig}>
          <div className="pro-required-orbit"><div className="pro-required-orbit-spin"><span>PRO</span><span>PRO</span></div></div>
          <div className="pro-required-crown">
            <div className="pro-required-bob">
              <div className="pro-required-wobble">
                <Slab3D depth={24} side="#d99a17"><Crown size={70} strokeWidth={1.8} /></Slab3D>
              </div>
            </div>
          </div>
          <div className="pro-required-lock">
            <div className="pro-required-bob" style={{ animationDelay: "-.6s" }}>
              <div className="pro-required-lock-body">
                <span className="pro-required-shackle" />
                <Slab3D depth={14} side="#12523b"><span className="pro-required-keyhole" /></Slab3D>
              </div>
            </div>
          </div>
          <span className="pro-required-spark" style={{ left: -150, top: -90, width: 18, height: 18 }}><Sparkle fill="currentColor" strokeWidth={0} /></span>
          <span className="pro-required-spark is-lilac" style={{ left: 120, top: -110, width: 14, height: 14, animationDelay: "-1s" }}><Sparkle fill="currentColor" strokeWidth={0} /></span>
          <span className="pro-required-spark" style={{ left: 130, top: 10, width: 22, height: 22, animationDelay: "-1.7s" }}><Sparkle fill="currentColor" strokeWidth={0} /></span>
          <span className="pro-required-spark is-green" style={{ left: -140, top: 20, width: 12, height: 12, animationDelay: "-.4s" }}><Sparkle fill="currentColor" strokeWidth={0} /></span>
        </div>
        <span ref={burst} className="pro-required-burst">
          {BURST.map((piece, index) => <i key={index} className={piece.round ? "is-round" : ""} style={{ background: piece.color } as CSSProperties} />)}
        </span>
      </div>

      <span className="pro-required-label"><Crown size={12} fill="currentColor" strokeWidth={0} aria-hidden="true" /> DÀNH CHO THÀNH VIÊN PRO</span>
      <h2 id="pro-required-title">Mở khóa bài học <span>Pro</span></h2>
      <p id="pro-required-description">Nâng cấp Pro để học nội dung này và tiếp tục hành trình của bạn.</p>

      <ul className="pro-required-perks">
        <li><span className="pro-required-perk-icon is-gold"><LockKeyholeOpen size={16} aria-hidden="true" /></span><span>Mở khóa <b>mọi bài học và chủ đề Pro</b></span></li>
        <li><span className="pro-required-perk-icon is-green"><Layers size={16} aria-hidden="true" /></span><span>Học không giới hạn <b>6 cấp độ A1 → C2</b></span></li>
        <li><span className="pro-required-perk-icon is-lilac"><Zap size={16} aria-hidden="true" /></span><span><b>Kích hoạt ngay</b> khi chuyển khoản VietQR</span></li>
      </ul>

      <button ref={upgradeButton} type="button" className="pro-required-upgrade" onClick={onUpgrade}
        onPointerEnter={unlock} onPointerLeave={() => setUnlocking(false)}
        onFocus={onUpgradeFocus} onBlur={() => setUnlocking(false)}>
        <span className="pro-required-upgrade-crown" aria-hidden="true"><Crown size={15} /></span>
        Nâng cấp ngay
        <ArrowRight className="pro-required-upgrade-arrow" size={19} aria-hidden="true" />
      </button>
      <button type="button" className="pro-required-later" onClick={requestClose}>Để sau</button>
    </div>
  </dialog>;
}
