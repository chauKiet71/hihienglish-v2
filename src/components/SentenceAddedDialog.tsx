import { useEffect, useRef } from "react";
import { Check, X } from "lucide-react";
import { useOverlayScrollLock } from "../lib/useOverlayScrollLock";
import "./sentence-added-dialog.css";

export function SentenceAddedDialog({ onClose }: { onClose: () => void }) {
  const dialog = useRef<HTMLDialogElement>(null);
  const confirm = useRef<HTMLButtonElement>(null);
  useOverlayScrollLock(true);
  useEffect(() => {
    const element = dialog.current;
    if (element && !element.open) element.showModal();
    confirm.current?.focus();
    return () => { document.querySelector<HTMLButtonElement>(".favorites-add")?.focus(); };
  }, []);
  return <dialog ref={dialog} className="sentence-added-dialog" aria-labelledby="sentence-added-title" aria-describedby="sentence-added-description" onClose={onClose}>
    <button type="button" className="sentence-added-close" aria-label="Đóng thông báo" onClick={() => dialog.current?.close()}><X size={20}/></button>
    <div className="sentence-added-icon" aria-hidden="true"><Check size={36} strokeWidth={3}/></div>
    <h2 id="sentence-added-title">Thêm thành công</h2>
    <p id="sentence-added-description">Câu của bạn đã được thêm vào Yêu thích.<br/>Bạn có thể luyện lại bất cứ lúc nào.</p>
    <button ref={confirm} type="button" className="sentence-added-confirm" onClick={() => dialog.current?.close()}>Đã hiểu <Check size={18} aria-hidden="true"/></button>
  </dialog>;
}
