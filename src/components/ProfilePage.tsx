import { useRef } from "react";
import type { FormEvent } from "react";
import { ArrowRight, BarChart3, BookOpen, Bookmark, Camera, Check, ChevronRight, Flame, Mail } from "lucide-react";
import type { Lesson, Sentence } from "../data/lessons";
import { lessons } from "../data/lessons";
import type { AppUser } from "../lib/auth";
import type { StudyState } from "../lib/storage";
import { useProfileViewModel } from "../useProfileViewModel";
import { ChangePasswordDialog } from "./ChangePasswordDialog";
import "./profile-identity.css";

function initials(name: string) {
  const words = name.trim().split(/\s+/);
  return (words.length > 1 ? `${words[0][0]}${words.at(-1)?.[0] ?? ""}` : words[0]?.[0] ?? "hi").toLocaleUpperCase("vi");
}

type Props = {
  user: AppUser | null; study: StudyState; lastLesson: Lesson | undefined; completedLessons: number; streak: number;
  savedSentences: Sentence[];
  onAvatarSaved: (url: string) => void; onLogin: () => void; onContinue: (lesson: Lesson, index: number) => void;
  onProgress: () => void; onSaved: () => void; onReview: () => void; onToggleSound: () => void; onLogout: () => Promise<void>;
};

export function ProfilePage({ user, study, lastLesson, completedLessons, streak, savedSentences,
  onAvatarSaved, onLogin, onContinue, onProgress, onSaved, onReview, onToggleSound, onLogout }: Props) {
  const vm = useProfileViewModel(user, onAvatarSaved);
  const avatarInput = useRef<HTMLInputElement>(null);
  const lesson = lastLesson ?? lessons[0];
  const position = lastLesson ? study.positions[lastLesson.id] ?? 0 : 0;
  async function submitPassword(event: FormEvent) { event.preventDefault(); await vm.changePassword(); }
  async function logout() { try { await onLogout(); } catch (cause) { vm.setFeedbackArea("account"); vm.setFeedback({ kind: "error", text: cause instanceof Error ? cause.message : "Chưa đăng xuất được. Vui lòng thử lại." }); } }

  return <div className="profile-page page-enter">
    <h1 className="sr-only">Trang cá nhân</h1>
    <section className="profile-card profile-identity" aria-label="Hồ sơ">
      <div className="profile-avatar-wrap">
        <div className="profile-avatar" aria-label={user?.avatarUrl ? `Ảnh đại diện của ${user.name}` : `Ảnh đại diện chữ ${user ? initials(user.name) : "hi"}`}>
          {user?.avatarUrl ? <img src={user.avatarUrl} alt="" /> : user ? initials(user.name) : "hi"}
        </div>
        {user && <>
          <button type="button" className="profile-camera" aria-label="Thay ảnh đại diện" title="Thay ảnh đại diện"
            disabled={vm.uploadingAvatar} onClick={() => avatarInput.current?.click()}><Camera size={21} /></button>
          <input ref={avatarInput} className="profile-avatar-input" type="file" accept="image/jpeg,image/png,image/webp"
            aria-label="Chọn ảnh đại diện" onChange={event => { const file = event.target.files?.[0]; if (file) void vm.saveAvatar(file); event.target.value = ""; }} />
        </>}
      </div>
      <div className="profile-identity-copy">
        <div className="profile-name-line"><h2>{user?.name ?? "Xin chào, bạn học!"}</h2>
        </div>
        {user ? <p className="profile-email"><Mail size={18} aria-hidden="true" />{user.email}</p> : <p className="profile-guest-note">Đăng nhập hoặc đăng ký để đồng bộ tiến độ giữa các thiết bị.</p>}
        {vm.uploadingAvatar && <p className="profile-avatar-progress" role="status">Đang tải ảnh đại diện…</p>}
      </div>
      {!user && <button type="button" className="profile-primary profile-login" onClick={onLogin}>Đăng nhập / Đăng ký <ArrowRight size={17}/></button>}
    </section>
    {vm.feedback && (vm.feedbackArea === "account" || vm.feedbackArea === "avatar") && <p className={`profile-feedback ${vm.feedback.kind}`} role={vm.feedback.kind === "error" ? "alert" : "status"}>{vm.feedback.text}</p>}

    <section className="profile-card profile-continue" aria-labelledby="profile-continue-title"><div><span className="profile-kicker"><BookOpen size={16}/> TIẾP TỤC HỌC</span><h2 id="profile-continue-title">{lastLesson ? lastLesson.title : "Bắt đầu từ bài học đầu tiên"}</h2><p>{lastLesson ? `${lastLesson.level} · Câu ${position + 1}/${lastLesson.sentences.length} · ${lastLesson.subtitle}` : "Mỗi câu hoàn thành là một bước tiến nhỏ của bạn."}</p></div><button className="profile-primary" type="button" onClick={() => onContinue(lesson, position)}>{lastLesson ? "Học tiếp" : "Bắt đầu học"} <ArrowRight size={18}/></button></section>

    <section className="profile-section" aria-labelledby="profile-stats-title"><div className="profile-section-heading"><div><h2 id="profile-stats-title">Một chút mỗi ngày</h2></div><button type="button" className="profile-text-button" onClick={onProgress}>Xem tiến độ <ArrowRight size={17}/></button></div><div className="profile-stats"><div><Check size={20}/><strong>{study.completed.length}</strong><span>Câu viết đúng</span></div><div><BookOpen size={20}/><strong>{completedLessons}</strong><span>Bài hoàn thành</span></div><div><Flame size={20}/><strong>{streak}</strong><span>Ngày liên tiếp</span></div></div></section>

    <section className="profile-section" aria-labelledby="profile-shortcuts-title"><div className="profile-section-heading"><div><h2 id="profile-shortcuts-title">Quay lại điều bạn thích</h2></div></div><div className="profile-shortcuts"><button type="button" onClick={onSaved}><Bookmark size={22}/><span><strong>Câu đã lưu</strong><small>{study.saved.length ? `${study.saved.length} câu đang chờ bạn` : "Chưa lưu câu nào — khám phá bài học để bắt đầu"}</small></span><ArrowRight size={18}/></button><button type="button" onClick={onReview} disabled={!savedSentences.length}><BarChart3 size={22}/><span><strong>Luyện lại câu đã lưu</strong><small>{savedSentences.length ? "Ôn lại những câu bạn đã chọn" : "Lưu ít nhất một câu để luyện lại"}</small></span><ArrowRight size={18}/></button></div></section>

    <section className="profile-section profile-settings" aria-labelledby="profile-settings-title"><div className="profile-section-heading"><div><h2 id="profile-settings-title">Cài đặt</h2></div></div><div className="profile-card">
      <div className="profile-setting-row"><div><strong>Âm thanh chúc mừng</strong><p>Bật hoặc tắt âm thanh khi hoàn thành câu.</p></div><button type="button" className={`profile-switch ${study.sound ? "on" : ""}`} role="switch" aria-checked={study.sound} aria-label="Âm thanh chúc mừng" onClick={onToggleSound}><span/></button></div>
      {user?.hasPassword && <button type="button" className="profile-setting-row profile-setting-action" aria-label="Đổi mật khẩu" aria-describedby="profile-password-description" aria-haspopup="dialog" onClick={vm.openPassword}><span className="profile-setting-copy"><strong>Đổi mật khẩu</strong><span id="profile-password-description">Cập nhật mật khẩu để bảo vệ tài khoản</span></span><ChevronRight size={21} aria-hidden="true"/></button>}
      {vm.feedback && vm.feedbackArea === "password" && !vm.editingPassword && <p className={`profile-feedback ${vm.feedback.kind}`} role={vm.feedback.kind === "error" ? "alert" : "status"}>{vm.feedback.text}</p>}
      {user && <button type="button" className="profile-setting-row profile-setting-action profile-logout" aria-label="Đăng xuất" aria-describedby="profile-logout-description" onClick={logout}><span className="profile-setting-copy"><strong>Đăng xuất</strong><span id="profile-logout-description">Đăng xuất khỏi tài khoản trên thiết bị này</span></span><ChevronRight size={21} aria-hidden="true"/></button>}
    </div></section>
    {user?.hasPassword && vm.editingPassword && <ChangePasswordDialog
      currentPassword={vm.currentPassword} onCurrentPasswordChange={vm.setCurrentPassword}
      newPassword={vm.newPassword} onNewPasswordChange={vm.setNewPassword}
      confirmPassword={vm.confirmPassword} onConfirmPasswordChange={vm.setConfirmPassword}
      busy={vm.busy} error={vm.feedback?.kind === "error" && vm.feedbackArea === "password" ? vm.feedback.text : null}
      onSubmit={submitPassword} onClose={vm.closePassword} />}
  </div>;
}
