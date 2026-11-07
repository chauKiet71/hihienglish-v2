import { ArrowRight, Crown, RefreshCw, ShieldCheck, Sparkles } from "lucide-react";
import type { ProSubscription } from "../lib/pro";

type Props = {
  status: "loading" | "ready" | "error";
  subscription: ProSubscription | null;
  onUpgrade: () => void;
  onRetry: () => void;
};

export function SidebarProCard({ status, subscription, onUpgrade, onRetry }: Props) {
  if (status === "loading") return <div className="sidebar-pro-active" role="status">
    <span className="sidebar-pro-active-icon" aria-hidden="true"><ShieldCheck size={24} /></span>
    <span className="sidebar-pro-active-copy">Đang kiểm tra trạng thái Pro…</span>
  </div>;

  if (status === "error") return <div className="sidebar-pro-active" role="status">
    <span className="sidebar-pro-active-icon" aria-hidden="true"><ShieldCheck size={24} /></span>
    <div className="sidebar-pro-active-copy"><strong>Chưa kiểm tra được Pro</strong>
      <button type="button" className="sidebar-pro-retry" onClick={onRetry}><RefreshCw size={14} aria-hidden="true" /> Thử lại</button></div>
  </div>;

  if (subscription) return <div className="sidebar-pro-active" aria-label="Trạng thái Pro đang hoạt động">
    <span className="sidebar-pro-active-icon" aria-hidden="true"><ShieldCheck size={25} /></span>
    <div className="sidebar-pro-active-copy"><strong>Pro của bạn đang hoạt động</strong>
      <span>{subscription.planName} · Có hiệu lực đến {new Date(subscription.endsAt).toLocaleDateString("vi-VN")}</span></div>
  </div>;

  return <div className="sidebar-pro-card" aria-label="Khám phá các gói Pro">
    <div className="sidebar-pro-art" aria-hidden="true"><Crown size={35} strokeWidth={1.7} /><Sparkles size={15} /></div>
    <div className="sidebar-pro-title">Nâng cấp <span>Pro</span></div>
    <p>Học không giới hạn cùng HihiEnglish</p>
    <button type="button" onClick={onUpgrade}>Nâng cấp ngay <ArrowRight size={17} aria-hidden="true" /></button>
  </div>;
}
