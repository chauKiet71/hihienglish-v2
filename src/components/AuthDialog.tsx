import { useEffect, useRef, useState } from "react";
import type { FormEvent } from "react";
import { ArrowLeft, ArrowRight, CheckCircle2, Eye, EyeOff, LockKeyhole, Mail, ShieldCheck, X } from "lucide-react";
import { appRequest } from "../lib/auth";
import type { AppUser } from "../lib/auth";
import "./auth.css";

type Mode = "login" | "register" | "verify" | "forgot" | "reset" | "reset-done" | "profile";
type GoogleApi = { accounts: { id: { initialize: (options: { client_id: string; callback: (response: { credential: string }) => void }) => void; renderButton: (target: HTMLElement, options: Record<string, unknown>) => void } } };
declare global { interface Window { google?: GoogleApi } }

export function AuthDialog({ user, onClose, onAuthenticated, onLogout }: {
  user: AppUser | null;
  onClose: () => void;
  onAuthenticated: (user: AppUser) => void;
  onLogout: () => Promise<void>;
}) {
  const dialog = useRef<HTMLDialogElement>(null);
  const googleTarget = useRef<HTMLDivElement>(null);
  const [mode, setMode] = useState<Mode>(user ? "profile" : "login");
  const [name, setName] = useState("");
  const [email, setEmail] = useState("");
  const [password, setPassword] = useState("");
  const [confirm, setConfirm] = useState("");
  const [code, setCode] = useState("");
  const [showPassword, setShowPassword] = useState(false);
  const [busy, setBusy] = useState(false);
  const [error, setError] = useState("");
  const [notice, setNotice] = useState("");
  const [googleReady, setGoogleReady] = useState(false);
  const [googleClientId, setGoogleClientId] = useState<string | null>(null);

  useEffect(() => {
    let active = true;
    appRequest<{ googleClientId: string | null }>("auth-config")
      .then(config => { if (active) setGoogleClientId(config.googleClientId); })
      .catch(() => { if (active) setGoogleClientId(null); });
    return () => { active = false; };
  }, []);

  useEffect(() => { dialog.current?.showModal(); }, []);
  useEffect(() => { if (user) setMode("profile"); }, [user]);
  useEffect(() => {
    if (!googleClientId || !["login", "register"].includes(mode)) return;
    if (window.google) { setGoogleReady(true); return; }
    const script = document.createElement("script");
    script.src = "https://accounts.google.com/gsi/client?hl=vi";
    script.async = true;
    script.onload = () => setGoogleReady(true);
    script.onerror = () => { setGoogleReady(false); setError("Chưa tải được đăng nhập Google. Hãy kiểm tra kết nối rồi mở lại hộp thoại."); };
    document.head.appendChild(script);
    return () => { script.remove(); };
  }, [mode, googleClientId]);
  useEffect(() => {
    if (!googleReady || !window.google || !googleTarget.current || !googleClientId || !["login", "register"].includes(mode)) return;
    window.google.accounts.id.initialize({ client_id: googleClientId, callback: async ({ credential }) => {
      setBusy(true); setError("");
      try { const result = await appRequest<{ user: AppUser }>("google", { credential }); onAuthenticated(result.user); }
      catch (cause) { setError(message(cause)); }
      finally { setBusy(false); }
    } });
    const target = googleTarget.current;
    let renderedWidth = 0;
    const renderGoogleButton = () => {
      const width = Math.min(400, Math.floor(target.clientWidth));
      if (!width || width === renderedWidth) return;
      renderedWidth = width;
      target.replaceChildren();
      window.google?.accounts.id.renderButton(target, { type: "standard", theme: "outline", size: "large", shape: "pill", text: "continue_with", logo_alignment: "center", width, locale: "vi" });
    };
    renderGoogleButton();
    const observer = new ResizeObserver(renderGoogleButton);
    observer.observe(target);
    return () => observer.disconnect();
  }, [googleReady, mode, onAuthenticated, googleClientId]);

  function changeMode(next: Mode) { setMode(next); setError(""); setNotice(""); setPassword(""); setConfirm(""); setCode(""); }
  async function submit(event: FormEvent<HTMLFormElement>) {
    event.preventDefault(); setError(""); setNotice("");
    if ((mode === "register" || mode === "reset") && password !== confirm) { setError("Hai mật khẩu chưa khớp."); return; }
    setBusy(true);
    try {
      if (mode === "login") {
        const result = await appRequest<{ user: AppUser }>("login", { email, password });
        onAuthenticated(result.user);
      } else if (mode === "register") {
        await appRequest("register", { name, email, password });
        changeMode("verify"); setNotice("Mã xác minh đã được gửi đến email của bạn.");
      } else if (mode === "verify") {
        const result = await appRequest<{ user: AppUser }>("verify", { email, code });
        onAuthenticated(result.user);
      } else if (mode === "forgot") {
        await appRequest("reset-request", { email });
        changeMode("reset"); setNotice("Nếu email có tài khoản dùng mật khẩu, mã 6 số đã được gửi đến hộp thư. Nếu bạn dùng Google, hãy đăng nhập bằng Google.");
      } else if (mode === "reset") {
        await appRequest("reset-confirm", { email, code, password });
        changeMode("reset-done");
      }
    } catch (cause) {
      const detail = message(cause);
      if (mode === "login" && detail.includes("chưa xác minh email")) {
        changeMode("verify");
        setNotice("Tài khoản chưa xác minh. Nhập mã trong email hoặc gửi lại mã mới.");
      } else setError(detail);
    }
    finally { setBusy(false); }
  }
  async function resend(purpose: "verify" | "reset") {
    setBusy(true); setError(""); setNotice("");
    try {
      await appRequest(purpose === "verify" ? "resend-verification" : "reset-request", { email });
      setNotice("Nếu tài khoản hợp lệ, một mã mới đã được gửi đến email của bạn.");
    } catch (cause) { setError(message(cause)); }
    finally { setBusy(false); }
  }

  const titles: Record<Mode, string> = {
    login: "Chào mừng bạn trở lại", register: "Tạo tài khoản", verify: "Kiểm tra hộp thư nhé",
    forgot: "Quên mật khẩu?", reset: "Tạo mật khẩu mới", "reset-done": "Mật khẩu đã đổi", profile: "Tài khoản của bạn",
  };
  const descriptions: Record<Mode, string> = {
    login: "", register: "",
    verify: `Nhập mã 6 số đã gửi đến ${email}.`, forgot: "Nhập email tài khoản để nhận mã đặt lại mật khẩu.",
    reset: `Nhập mã đã gửi đến ${email} và chọn mật khẩu mới.`, "reset-done": "Bạn có thể đăng nhập bằng mật khẩu mới ngay bây giờ.",
    profile: "Hành trình học của bạn được lưu trong tài khoản này.",
  };
  return <dialog ref={dialog} className={`auth-dialog${mode === "register" ? " auth-register" : ""}`} onClose={onClose} onCancel={onClose} aria-labelledby="auth-title">
    <div className="auth-panel">
      <button className="auth-close" type="button" aria-label="Đóng" onClick={() => dialog.current?.close()}><X size={19}/></button>
      <div className="auth-mark auth-brand-logo"><img src="/hihi-logo.png" alt="Hihi English" width={49} height={49}/></div>
      <p className="auth-eyebrow">HIHI ENGLISH</p>
      <h2 id="auth-title">{titles[mode]}</h2>
      {descriptions[mode] && <p className="auth-description">{descriptions[mode]}</p>}
      {error && <div className="auth-feedback is-error" role="alert">{error}</div>}
      {notice && <div className="auth-feedback is-success" role="status">{notice}</div>}

      {mode === "profile" && user && <div className="auth-profile">
        <div className="auth-profile-avatar">{user.avatarUrl ? <img src={user.avatarUrl} alt="" /> : user.name.trim().charAt(0).toUpperCase()}</div>
        <strong>{user.name}</strong><span>{user.email}</span>
        <div className="auth-profile-note"><ShieldCheck size={17}/> Tiến độ học thuộc tài khoản này</div>
        <button className="auth-primary" type="button" onClick={() => dialog.current?.close()}>Tiếp tục học <ArrowRight size={18}/></button>
        <button className="auth-link" type="button" disabled={busy} onClick={async () => { setBusy(true); try { await onLogout(); dialog.current?.close(); } catch (cause) { setError(message(cause)); } finally { setBusy(false); } }}>Đăng xuất</button>
      </div>}

      {mode === "reset-done" && <div className="auth-done"><CheckCircle2 size={46}/><button className="auth-primary" type="button" onClick={() => changeMode("login")}>Về đăng nhập <ArrowRight size={18}/></button></div>}

      {!["profile", "reset-done"].includes(mode) && <form className="auth-form" onSubmit={submit}>
        {mode === "register" && <label>Họ và tên<input required autoComplete="name" minLength={2} maxLength={80} value={name} onChange={event => setName(event.target.value)} placeholder="Tên của bạn"/></label>}
        {["login", "register", "forgot"].includes(mode) && <label>Email<div className="auth-input-icon"><Mail size={17}/><input required type="email" autoComplete="email" value={email} onChange={event => setEmail(event.target.value)} placeholder="ban@example.com"/></div></label>}
        {["verify", "reset"].includes(mode) && <label>Mã 6 số<div className="auth-input-icon"><ShieldCheck size={17}/><input required inputMode="numeric" autoComplete="one-time-code" pattern="[0-9]{6}" maxLength={6} value={code} onChange={event => setCode(event.target.value.replace(/\D/g, "").slice(0, 6))} placeholder="000000"/></div></label>}
        {["login", "register", "reset"].includes(mode) && <label>{mode === "reset" ? "Mật khẩu mới" : "Mật khẩu"}<div className="auth-input-icon"><LockKeyhole size={17}/><input required type={showPassword ? "text" : "password"} autoComplete={mode === "login" ? "current-password" : "new-password"} minLength={mode === "login" ? undefined : 10} maxLength={128} value={password} onChange={event => setPassword(event.target.value)} placeholder={mode === "login" ? "Nhập mật khẩu" : "Ít nhất 10 ký tự"}/><button type="button" aria-label={showPassword ? "Ẩn mật khẩu" : "Hiện mật khẩu"} onClick={() => setShowPassword(!showPassword)}>{showPassword ? <EyeOff size={17}/> : <Eye size={17}/>}</button></div></label>}
        {["register", "reset"].includes(mode) && <label>Xác nhận mật khẩu<input required type={showPassword ? "text" : "password"} autoComplete="new-password" minLength={10} maxLength={128} value={confirm} onChange={event => setConfirm(event.target.value)} placeholder="Nhập lại mật khẩu"/></label>}
        {mode === "login" && <button className="auth-forgot" type="button" onClick={() => changeMode("forgot")}>Quên mật khẩu?</button>}
        <button className="auth-primary" type="submit" disabled={busy}>{busy ? "Đang xử lý…" : ({ login: "Đăng nhập", register: "Tạo tài khoản", verify: "Xác minh email", forgot: "Gửi mã qua email", reset: "Đặt lại mật khẩu" } as Record<string, string>)[mode]} {!busy && <ArrowRight size={18}/>}</button>
      </form>}

      {["login", "register"].includes(mode) && <><div className="auth-divider"><span>hoặc</span></div><div className="auth-google-wrap">{googleClientId ? <div className="auth-google-button"><div ref={googleTarget} className="auth-google" aria-label="Tiếp tục với Google"/><span className="auth-google-face" aria-hidden="true"><svg viewBox="0 0 24 24" width="18" height="18"><path fill="#4285F4" d="M21.6 12.23c0-.71-.06-1.39-.18-2.05H12v3.88h5.38a4.6 4.6 0 0 1-2 3.02v2.51h3.24c1.9-1.75 2.98-4.33 2.98-7.36Z"/><path fill="#34A853" d="M12 22c2.7 0 4.96-.9 6.62-2.41l-3.24-2.51c-.9.6-2.04.96-3.38.96-2.6 0-4.81-1.76-5.6-4.12H3.05v2.59A10 10 0 0 0 12 22Z"/><path fill="#FBBC05" d="M6.4 13.92a6 6 0 0 1 0-3.84V7.49H3.05a10 10 0 0 0 0 9.02l3.35-2.59Z"/><path fill="#EA4335" d="M12 5.96c1.47 0 2.79.5 3.82 1.5l2.86-2.86A9.6 9.6 0 0 0 12 2a10 10 0 0 0-8.95 5.49l3.35 2.59A5.98 5.98 0 0 1 12 5.96Z"/></svg><span>Tiếp tục với Google</span></span></div> : <button className="auth-google-unavailable" type="button" disabled aria-label="Tiếp tục với Google, tạm thời chưa khả dụng"><b>G</b> Tiếp tục với Google</button>}</div>{!googleClientId && <p className="auth-google-hint">Tạm thời chưa khả dụng</p>}</>}
      {mode === "login" && <p className="auth-switch">Chưa có tài khoản? <button type="button" onClick={() => changeMode("register")}>Đăng ký</button></p>}
      {mode === "register" && <p className="auth-switch">Đã có tài khoản? <button type="button" onClick={() => changeMode("login")}>Đăng nhập</button></p>}
      {["verify", "reset"].includes(mode) && <button className="auth-resend" type="button" disabled={busy} onClick={() => resend(mode === "verify" ? "verify" : "reset")}>Gửi lại mã</button>}
      {["forgot", "verify", "reset"].includes(mode) && <button className="auth-back" type="button" onClick={() => changeMode("login")}><ArrowLeft size={16}/> Về đăng nhập</button>}
    </div>
    <div className="auth-aside" aria-hidden="true"><div className="auth-aside-art"><span>✦</span><span>hi!</span><i/><b>✓</b></div><p>Mỗi ngày một chút,<br/>giỏi hơn từng câu.</p><small>Học hôm nay. Tiếp tục ở bất cứ đâu.</small></div>
  </dialog>;
}

function message(cause: unknown) { return cause instanceof Error ? cause.message : "Có lỗi xảy ra. Vui lòng thử lại."; }
