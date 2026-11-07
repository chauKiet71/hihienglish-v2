import { useEffect, useRef, useState } from "react";
import type { FormEvent } from "react";
import { Eye, EyeOff, LockKeyhole, X } from "lucide-react";
import { useOverlayScrollLock } from "../lib/useOverlayScrollLock";
import "./change-password.css";

type FieldProps = {
  id: string;
  label: string;
  placeholder: string;
  autoComplete: "current-password" | "new-password";
  value: string;
  onChange: (value: string) => void;
  minLength?: number;
};

function PasswordField({ id, label, placeholder, autoComplete, value, onChange, minLength }: FieldProps) {
  const [visible, setVisible] = useState(false);
  return <div className="change-password-field">
    <label htmlFor={id}>{label}</label>
    <div className="change-password-input">
      <LockKeyhole size={19} aria-hidden="true" />
      <input id={id} type={visible ? "text" : "password"} required autoComplete={autoComplete}
        minLength={minLength} maxLength={128} value={value} onChange={event => onChange(event.target.value)}
        placeholder={placeholder} autoFocus={id === "current-password"} />
      <button type="button" aria-label={`${visible ? "Ẩn" : "Hiện"} ${label.toLowerCase()}`} aria-pressed={visible}
        onClick={() => setVisible(current => !current)}>{visible ? <EyeOff size={19} /> : <Eye size={19} />}</button>
    </div>
  </div>;
}

export function ChangePasswordDialog({ currentPassword, onCurrentPasswordChange, newPassword, onNewPasswordChange,
  confirmPassword, onConfirmPasswordChange, busy, error, onSubmit, onClose }: {
  currentPassword: string; onCurrentPasswordChange: (value: string) => void;
  newPassword: string; onNewPasswordChange: (value: string) => void;
  confirmPassword: string; onConfirmPasswordChange: (value: string) => void;
  busy: boolean; error: string | null; onSubmit: (event: FormEvent<HTMLFormElement>) => void; onClose: () => void;
}) {
  const dialog = useRef<HTMLDialogElement>(null);
  useOverlayScrollLock(true);
  useEffect(() => {
    const element = dialog.current;
    if (element && !element.open) element.showModal();
  }, []);

  return <dialog ref={dialog} className="change-password-dialog" aria-labelledby="change-password-title"
    onClose={onClose} onCancel={event => { if (busy) event.preventDefault(); }}>
    <div className="change-password-panel">
      <button type="button" className="change-password-close" aria-label="Đóng form đổi mật khẩu" disabled={busy}
        onClick={() => dialog.current?.close()}><X size={23} /></button>
      <div className="change-password-mark" aria-hidden="true"><LockKeyhole size={22}/></div>
      <h2 id="change-password-title">Đổi mật khẩu</h2>
      <p className="change-password-description">Giữ tài khoản của bạn luôn an toàn.</p>
      <form onSubmit={onSubmit}>
        <PasswordField id="current-password" label="Mật khẩu hiện tại" placeholder="Nhập mật khẩu hiện tại"
          autoComplete="current-password" value={currentPassword} onChange={onCurrentPasswordChange} />
        <PasswordField id="new-password" label="Mật khẩu mới" placeholder="Nhập mật khẩu mới"
          autoComplete="new-password" minLength={10} value={newPassword} onChange={onNewPasswordChange} />
        <PasswordField id="confirm-password" label="Xác nhận mật khẩu mới" placeholder="Nhập lại mật khẩu mới"
          autoComplete="new-password" minLength={10} value={confirmPassword} onChange={onConfirmPasswordChange} />
        {error && <p className="change-password-error" role="alert">{error}</p>}
        <button className="change-password-submit" type="submit" disabled={busy}>{busy ? "Đang đổi mật khẩu…" : "Đổi mật khẩu"}</button>
      </form>
    </div>
  </dialog>;
}
