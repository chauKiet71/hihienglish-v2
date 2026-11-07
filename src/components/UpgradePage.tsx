import { useState } from "react";
import { ArrowRight, Check, Crown, RefreshCw, ShieldCheck } from "lucide-react";
import type { AppUser } from "../lib/auth";
import type { ProSubscription } from "../lib/pro";
import { discountedPrice, formatProDuration, formatVnd } from "../lib/pro";
import { useUpgradeViewModel } from "../useUpgradeViewModel";
import { UpgradePaymentDialog } from "./UpgradePaymentDialog";

type Props = { user: AppUser | null; subscription: ProSubscription | null; subscriptionError: boolean; onBrowseLessons: () => void; onLogin: () => void; onPaid: () => void };

export function UpgradePage({ user, subscription, subscriptionError, onBrowseLessons, onLogin, onPaid }: Props) {
  const [paymentOpen, setPaymentOpen] = useState(false);
  const { plans, status, selectedPlan, selectedId, setSelectedId, retry } = useUpgradeViewModel();
  const endsAt = subscription ? new Date(subscription.endsAt).toLocaleDateString("vi-VN") : "";

  return <div className="upgrade-page page-enter">
    {subscription && <section className="upgrade-status" aria-label="Trạng thái Pro">
      <div className="upgrade-status-icon"><ShieldCheck size={23} /></div>
      <div><strong>Pro của bạn đang hoạt động</strong><p><span>{subscription.planName}</span><span className="upgrade-status-divider"> · </span><span className="upgrade-status-expiry">Có hiệu lực đến {endsAt}</span></p></div>
    </section>}
    {user && subscriptionError && <p className="upgrade-status-error" role="status">Chưa kiểm tra được trạng thái Pro của tài khoản. Hãy tải lại trang để thử lại.</p>}

    <section className="upgrade-plans-section" id="upgrade-plans" aria-labelledby="upgrade-plans-title">
      <div className="upgrade-section-heading"><h1 id="upgrade-plans-title">Gói Pro phù hợp với bạn</h1></div>
      {status === "loading" && <div className="upgrade-state" role="status">Đang tải các gói Pro…</div>}
      {status === "error" && <div className="upgrade-state" role="alert"><strong>Chưa tải được danh sách gói.</strong><p>Vui lòng thử lại sau ít phút.</p><button type="button" onClick={retry}><RefreshCw size={17} /> Thử lại</button></div>}
      {status === "ready" && plans.length === 0 && <div className="upgrade-state"><strong>Chưa có gói Pro đang mở.</strong><p>Hãy quay lại sau; bạn vẫn có thể học miễn phí ngay bây giờ.</p><button type="button" onClick={onBrowseLessons}>Xem bài học <ArrowRight size={17} /></button></div>}
      {status === "ready" && plans.length > 0 && <>
        <div className="upgrade-plans" role="group" aria-label="Chọn gói Pro">
          {plans.map(plan => {
            const selected = selectedId === plan.id;
            return <button className={`upgrade-plan ${selected ? "selected" : ""}`} type="button" key={plan.id} onClick={() => setSelectedId(plan.id)} aria-pressed={selected}>
              <span className="upgrade-plan-top"><span className="upgrade-plan-icon"><Crown size={21} /></span>{plan.discount > 0 && <span className="upgrade-discount">Giảm {plan.discount}%</span>}</span>
              <strong>{plan.name}</strong><span className="upgrade-duration">Thời hạn {formatProDuration(plan)}</span>
              <span className="upgrade-price">{formatVnd(discountedPrice(plan))}</span>
              {plan.discount > 0 && <span className="upgrade-original">{formatVnd(plan.price)}</span>}
              <span className="upgrade-select"><span>{selected && <Check size={14} />}</span>{selected ? "Đã chọn" : "Chọn gói"}</span>
            </button>;
          })}
        </div>
          {selectedPlan && <div className="upgrade-summary" aria-live="polite"><div><span>GÓI BẠN ĐANG XEM</span><strong>{selectedPlan.name} · {formatProDuration(selectedPlan)}</strong><p>Số tiền thanh toán: <b>{formatVnd(discountedPrice(selectedPlan))}</b></p></div><div className="upgrade-checkout"><button type="button" onClick={() => setPaymentOpen(true)}>Thanh toán <ArrowRight size={18} aria-hidden="true" /></button></div></div>}
      </>}
    </section>
    {paymentOpen && selectedPlan && <UpgradePaymentDialog plan={selectedPlan} user={user} onBrowseLessons={onBrowseLessons}
      onLogin={() => { setPaymentOpen(false); onLogin(); }} onPaid={onPaid}
      onClose={() => setPaymentOpen(false)} />}
  </div>;
}
