import { useEffect, useRef, useState } from "react";
import { ArrowRight, Building2, Check, Copy, Crown, QrCode, RefreshCw, ShieldCheck, X } from "lucide-react";
import type { AppUser } from "../lib/auth";
import { appRequest } from "../lib/auth";
import type { ProPayment, ProPlan } from "../lib/pro";
import { discountedPrice, formatProDuration, formatVnd } from "../lib/pro";
import { useOverlayScrollLock } from "../lib/useOverlayScrollLock";
import "./upgrade-payment.css";

export function UpgradePaymentDialog({ plan, user, onClose, onLogin, onPaid, onBrowseLessons }: {
  plan: ProPlan; user: AppUser | null; onClose: () => void; onLogin: () => void; onPaid: () => void; onBrowseLessons: () => void;
}) {
  const dialog = useRef<HTMLDialogElement>(null);
  const paidCallback = useRef(onPaid);
  const notified = useRef(false);
  const [payment, setPayment] = useState<ProPayment | null>(null);
  const [busy, setBusy] = useState(false);
  const [error, setError] = useState("");
  const [pollError, setPollError] = useState(false);
  const [imageError, setImageError] = useState(false);
  const [copied, setCopied] = useState("");
  const [retry, setRetry] = useState(0);
  paidCallback.current = onPaid;
  useOverlayScrollLock(true);

  useEffect(() => {
    const element = dialog.current;
    if (element && !element.open) element.showModal();
  }, []);
  useEffect(() => {
    if (!user) return;
    let active = true;
    setBusy(true); setError(""); setPayment(null); setImageError(false); notified.current = false;
    appRequest<{ payment: ProPayment }>("payments", { planId: plan.id })
      .then(result => { if (active) setPayment(result.payment); })
      .catch(cause => { if (active) setError(cause instanceof Error ? cause.message : "Chưa tạo được mã thanh toán."); })
      .finally(() => { if (active) setBusy(false); });
    return () => { active = false; };
  }, [user?.id, plan.id, retry]);

  useEffect(() => {
    if (!payment || payment.status !== "pending") return;
    let active = true;
    const timer = window.setInterval(() => {
      appRequest<{ payment: { status: ProPayment["status"] } }>(`payments/${payment.id}`)
        .then(result => {
          if (!active) return;
          setPollError(false);
          if (result.payment.status !== "pending") {
            setPayment(current => current ? { ...current, status: result.payment.status } : current);
            if (result.payment.status === "paid" && !notified.current) { notified.current = true; paidCallback.current(); }
          }
        }).catch(() => { if (active) setPollError(true); });
    }, 4000);
    return () => { active = false; window.clearInterval(timer); };
  }, [payment?.id, payment?.status]);

  async function copy(value: string, label: string) {
    try { await navigator.clipboard.writeText(value); setCopied(label); window.setTimeout(() => setCopied(""), 2200); }
    catch { setCopied("Không sao chép được. Hãy chọn và sao chép thủ công."); }
  }

  const isPaid = payment?.status === "paid";

  return <dialog ref={dialog} className={`upgrade-payment-dialog${isPaid ? " is-success" : ""}`}
    aria-labelledby={isPaid ? "upgrade-success-title" : "upgrade-payment-title"}
    aria-describedby={isPaid ? "upgrade-success-description" : "upgrade-payment-description"} onClose={onClose}>
    {isPaid ? <div className="upgrade-success-panel">
      <button className="upgrade-success-close" type="button" aria-label="Đóng thông báo nâng cấp thành công" onClick={() => dialog.current?.close()}><X size={22} /></button>
      <div className="upgrade-success-art" aria-hidden="true">
        <span className="upgrade-success-spark spark-1" /><span className="upgrade-success-spark spark-2" />
        <span className="upgrade-success-spark spark-3" /><span className="upgrade-success-spark spark-4" />
        <span className="upgrade-success-spark spark-5" /><span className="upgrade-success-spark spark-6" />
        <span className="upgrade-success-spark spark-7" /><span className="upgrade-success-spark spark-8" />
        <span className="upgrade-success-badge"><Crown size={62} strokeWidth={2.2} fill="currentColor" /></span>
        <span className="upgrade-success-check"><Check size={24} strokeWidth={3.4} /></span>
      </div>
      <h2 id="upgrade-success-title">Nâng cấp <span>Pro</span> thành công!</h2>
      <div id="upgrade-success-description" className="upgrade-success-copy">
        <p>Tài khoản của bạn đã được nâng cấp lên gói Pro.</p>
        <p>Bắt đầu trải nghiệm học tập cùng HihiEnglish.</p>
      </div>
      <button className="upgrade-success-start" type="button" onClick={() => { dialog.current?.close(); onBrowseLessons(); }}>
        Bắt đầu trải nghiệm <ArrowRight size={20} aria-hidden="true" />
      </button>
    </div> : <div className="upgrade-payment-panel">
      <header className="upgrade-payment-header">
        <span className="upgrade-payment-mark" aria-hidden="true"><Building2 size={26} /></span>
        <div><p className="upgrade-payment-eyebrow">THANH TOÁN QUA SEPAY</p>
          <h2 id="upgrade-payment-title">Quét QR chuyển khoản</h2>
          <p id="upgrade-payment-description">Mã QR điền sẵn số tiền và nội dung chuyển khoản của đơn này.</p></div>
        <button className="upgrade-payment-close" type="button" aria-label="Đóng thông tin thanh toán" onClick={() => dialog.current?.close()}><X size={22} /></button>
      </header>

      <div className="upgrade-payment-summary">
        <div><span>GÓI ĐÃ CHỌN</span><strong>{payment?.planName ?? plan.name}</strong><small><Crown size={14} aria-hidden="true" /> {payment ? formatProDuration(payment) : formatProDuration(plan)} sử dụng</small></div>
        <div><span>SỐ TIỀN THANH TOÁN</span><strong>{formatVnd(payment?.amount ?? discountedPrice(plan))}</strong><small>Thanh toán một lần</small></div>
      </div>

      {!user ? <div className="upgrade-payment-state"><ShieldCheck size={34} aria-hidden="true" /><h3>Đăng nhập để tiếp tục</h3><p>Mỗi đơn thanh toán cần gắn với tài khoản học viên để Pro được kích hoạt đúng người.</p><button type="button" onClick={onLogin}>Đăng nhập hoặc đăng ký</button></div>
        : busy ? <div className="upgrade-payment-state" role="status"><RefreshCw size={32} className="upgrade-payment-spin" aria-hidden="true" /><h3>Đang tạo mã thanh toán…</h3></div>
        : error ? <div className="upgrade-payment-state" role="alert"><QrCode size={34} aria-hidden="true" /><h3>Chưa tạo được mã thanh toán</h3><p>{error}</p><button type="button" onClick={() => setRetry(value => value + 1)}>Thử lại</button></div>
        : payment && payment.status !== "pending" ? <div className="upgrade-payment-state" role="alert"><ShieldCheck size={34} aria-hidden="true" /><h3>Đơn thanh toán không còn hiệu lực</h3><p>Vui lòng liên hệ hỗ trợ nếu bạn đã chuyển khoản.</p></div>
        : payment && <>
          <div className="upgrade-payment-columns">
            <section className="upgrade-payment-qr" aria-label="Mã QR thanh toán">
              {imageError ? <div className="upgrade-payment-qr-placeholder"><QrCode size={65} strokeWidth={1.4} aria-hidden="true" /><strong>Chưa tải được mã QR</strong><p>Bạn vẫn có thể chuyển khoản theo thông tin bên cạnh.</p></div>
                : <img className="upgrade-payment-qr-image" src={payment.qrUrl} alt={`Mã QR chuyển khoản ${formatVnd(payment.amount)} với nội dung ${payment.transferCode}`} onError={() => setImageError(true)} />}
              <span className="upgrade-payment-qr-caption">Quét bằng ứng dụng ngân hàng</span>
            </section>
            <section className="upgrade-payment-bank" aria-label="Thông tin chuyển khoản">
              <div className="upgrade-payment-bank-icon"><Building2 size={23} aria-hidden="true" /></div>
              <h3>Thông tin chuyển khoản</h3>
              <dl><div><dt>NGÂN HÀNG</dt><dd>{payment.bank}</dd></div>
                <div><dt>SỐ TÀI KHOẢN</dt><dd>{payment.account}<button type="button" aria-label="Sao chép số tài khoản" onClick={() => copy(payment.account, "Đã sao chép số tài khoản")}><Copy size={15} /></button></dd></div>
                <div><dt>CHỦ TÀI KHOẢN</dt><dd>{payment.holder}</dd></div>
                <div><dt>SỐ TIỀN</dt><dd>{formatVnd(payment.amount)}</dd></div></dl>
              <span className="upgrade-payment-pending">Đang chờ ngân hàng xác nhận</span>
            </section>
          </div>
          <div className="upgrade-payment-transfer"><div><span>NỘI DUNG CHUYỂN KHOẢN BẮT BUỘC</span><strong>{payment.transferCode}</strong></div><button type="button" onClick={() => copy(payment.transferCode, "Đã sao chép nội dung chuyển khoản")}><Copy size={16} /> Sao chép</button></div>
          {copied && <p className="upgrade-payment-copy-notice" role="status">{copied}</p>}
          {pollError && <p className="upgrade-payment-poll-error" role="status">Chưa kiểm tra được trạng thái thanh toán. Mã chuyển khoản của bạn vẫn có hiệu lực; trang sẽ tự thử lại.</p>}
        </>}
    </div>}
  </dialog>;
}
