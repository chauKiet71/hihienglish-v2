import { useEffect, useRef } from "react";
import { ArrowRight, Bookmark, CloudUpload } from "lucide-react";
import "./auth.css";

export function ProgressImportDialog({ onChoose }: { onChoose: (importLocal: boolean) => void }) {
  const dialog = useRef<HTMLDialogElement>(null);
  useEffect(() => { dialog.current?.showModal(); }, []);
  return <dialog ref={dialog} className="auth-dialog auth-import" aria-labelledby="import-title" onCancel={event => event.preventDefault()}>
    <div className="auth-panel">
      <div className="auth-mark"><CloudUpload size={26}/></div>
      <p className="auth-eyebrow">LƯU HÀNH TRÌNH HỌC</p>
      <h2 id="import-title">Bạn đã học trên thiết bị này</h2>
      <p className="auth-description">Bạn muốn đưa tiến độ hiện có vào tài khoản để tiếp tục ở thiết bị khác không?</p>
      <div className="auth-import-note"><Bookmark size={19}/><span>Câu đã lưu, bài đã hoàn thành và ngày học sẽ đi cùng bạn.</span></div>
      <button className="auth-primary" type="button" onClick={() => onChoose(true)}>Đưa tiến độ vào tài khoản <ArrowRight size={18}/></button>
      <button className="auth-link auth-import-skip" type="button" onClick={() => onChoose(false)}>Bắt đầu lại với tài khoản này</button>
    </div>
    <div className="auth-aside" aria-hidden="true"><div className="auth-aside-art"><span>✦</span><span>hi!</span><i/><b>✓</b></div><p>Mang theo những<br/>bước tiến nhỏ.</p></div>
  </dialog>;
}
