import { useEffect, useRef } from "react";
import { ArrowRight, Crown, LockKeyhole, X } from "lucide-react";
import "./pro-required-dialog.css";

export function ProRequiredDialog({ onClose, onUpgrade }: { onClose: () => void; onUpgrade: () => void }) {
  const dialog = useRef<HTMLDialogElement>(null);
  const upgradeButton = useRef<HTMLButtonElement>(null);
  useEffect(() => {
    const element = dialog.current;
    if (element && !element.open) element.showModal();
    upgradeButton.current?.focus();
  }, []);
  return <dialog ref={dialog} className="pro-required-dialog" aria-labelledby="pro-required-title" aria-describedby="pro-required-description" onClose={onClose}
    onClick={event => { if (event.target !== event.currentTarget) return; const bounds = event.currentTarget.getBoundingClientRect(); if (event.clientX < bounds.left || event.clientX > bounds.right || event.clientY < bounds.top || event.clientY > bounds.bottom) dialog.current?.close(); }}>
    <div className="pro-required-panel">
      <button type="button" className="pro-required-close" aria-label="Đóng thông báo Pro" onClick={() => dialog.current?.close()}><X size={21}/></button>
      <div className="pro-required-art" aria-hidden="true"><Crown size={45} strokeWidth={1.8}/><span><LockKeyhole size={16}/></span></div>
      <span className="pro-required-label">DÀNH CHO THÀNH VIÊN PRO</span>
      <h2 id="pro-required-title">Mở khóa bài học <span>Pro</span></h2>
      <p id="pro-required-description">Nâng cấp Pro để học nội dung này và tiếp tục hành trình của bạn.</p>
      <button ref={upgradeButton} type="button" className="pro-required-upgrade" onClick={onUpgrade}>Nâng cấp ngay <ArrowRight size={19}/></button>
      <button type="button" className="pro-required-later" onClick={() => dialog.current?.close()}>Để sau</button>
    </div>
  </dialog>;
}
