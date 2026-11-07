import type { StudyState } from "./storage";

export type AppUser = { id: string; email: string; name: string; hasPassword: boolean; study: StudyState | null; avatarUrl?: string | null };

export async function appRequest<T>(path: string, payload?: unknown): Promise<T> {
  let response: Response;
  try {
    response = await fetch(`/api/app/${path}`, {
      method: payload === undefined ? "GET" : "POST",
      headers: payload === undefined ? undefined : { "Content-Type": "application/json" },
      body: payload === undefined ? undefined : JSON.stringify(payload),
      credentials: "same-origin",
    });
  } catch { throw new Error("Không thể kết nối máy chủ. Vui lòng thử lại."); }
  const data = await response.json().catch(() => ({}));
  if (!response.ok) throw new Error(typeof data.error === "string" ? data.error : "Có lỗi xảy ra. Vui lòng thử lại.");
  return data as T;
}
