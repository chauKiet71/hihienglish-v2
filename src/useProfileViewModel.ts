import { useEffect, useState } from "react";
import type { AppUser } from "./lib/auth";
import { appRequest } from "./lib/auth";

const message = (cause: unknown) => cause instanceof Error ? cause.message : "Có lỗi xảy ra. Vui lòng thử lại.";

export function useProfileViewModel(user: AppUser | null, onNameSaved: (name: string) => void, onAvatarSaved: (url: string) => void) {
  const [name, setName] = useState(user?.name ?? "");
  const [editingName, setEditingName] = useState(false);
  const [currentPassword, setCurrentPassword] = useState("");
  const [newPassword, setNewPassword] = useState("");
  const [confirmPassword, setConfirmPassword] = useState("");
  const [editingPassword, setEditingPassword] = useState(false);
  const [busy, setBusy] = useState(false);
  const [uploadingAvatar, setUploadingAvatar] = useState(false);
  const [feedback, setFeedback] = useState<{ kind: "success" | "error"; text: string } | null>(null);
  const [feedbackArea, setFeedbackArea] = useState<"name" | "password" | "avatar">("name");

  useEffect(() => { setName(user?.name ?? ""); setEditingName(false); setEditingPassword(false); setFeedback(null); }, [user?.id]);

  async function saveName() {
    setFeedbackArea("name");
    const trimmed = name.trim().replace(/\s+/g, " ");
    if (trimmed.length < 2 || trimmed.length > 80) { setFeedback({ kind: "error", text: "Tên hiển thị cần từ 2 đến 80 ký tự." }); return; }
    setBusy(true); setFeedback(null);
    try {
      const result = await appRequest<{ user: AppUser }>("profile", { name: trimmed });
      onNameSaved(result.user.name);
      setName(result.user.name);
      setEditingName(false);
      setFeedback({ kind: "success", text: "Đã cập nhật tên hiển thị." });
    } catch (cause) { setFeedback({ kind: "error", text: message(cause) }); }
    finally { setBusy(false); }
  }

  async function saveAvatar(file: File) {
    setFeedbackArea("avatar"); setFeedback(null);
    if (!["image/jpeg", "image/png", "image/webp"].includes(file.type)) {
      setFeedback({ kind: "error", text: "Chỉ hỗ trợ ảnh JPG, PNG hoặc WebP." }); return;
    }
    if (!file.size || file.size > 2 * 1024 * 1024) {
      setFeedback({ kind: "error", text: "Ảnh cần nhỏ hơn 2 MB." }); return;
    }
    setUploadingAvatar(true);
    try {
      const form = new FormData();
      form.set("avatar", file);
      const response = await fetch("/api/app/avatar", { method: "POST", body: form, credentials: "same-origin" });
      const result = await response.json().catch(() => ({}));
      if (!response.ok || typeof result.avatarUrl !== "string") throw new Error(typeof result.error === "string" ? result.error : "Chưa tải được ảnh đại diện. Vui lòng thử lại.");
      onAvatarSaved(result.avatarUrl);
      setFeedback({ kind: "success", text: "Đã cập nhật ảnh đại diện." });
    } catch (cause) { setFeedback({ kind: "error", text: message(cause) }); }
    finally { setUploadingAvatar(false); }
  }

  async function changePassword() {
    setFeedbackArea("password");
    if (newPassword !== confirmPassword) { setFeedback({ kind: "error", text: "Hai mật khẩu mới chưa khớp." }); return; }
    if (newPassword.length < 10 || newPassword.length > 128) { setFeedback({ kind: "error", text: "Mật khẩu mới cần từ 10 đến 128 ký tự." }); return; }
    setBusy(true); setFeedback(null);
    try {
      await appRequest("change-password", { currentPassword, newPassword });
      setCurrentPassword(""); setNewPassword(""); setConfirmPassword(""); setEditingPassword(false);
      setFeedback({ kind: "success", text: "Đã đổi mật khẩu. Các phiên khác đã đăng xuất." });
    } catch (cause) { setFeedback({ kind: "error", text: message(cause) }); }
    finally { setBusy(false); }
  }

  function openPassword() { setFeedback(null); setEditingPassword(true); }
  function closePassword() {
    setCurrentPassword(""); setNewPassword(""); setConfirmPassword("");
    setEditingPassword(false);
  }

  return { name, setName, editingName, setEditingName, currentPassword, setCurrentPassword,
    newPassword, setNewPassword, confirmPassword, setConfirmPassword, editingPassword,
    setEditingPassword, busy, uploadingAvatar, feedback, feedbackArea, setFeedback, setFeedbackArea,
    saveName, saveAvatar, changePassword, openPassword, closePassword };
}
