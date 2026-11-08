import type { AppUser } from "./auth";

export type AccountDisplay = Pick<AppUser, "id" | "name" | "avatarUrl">;
const cacheKey = "hihi-account-display";

// Presentation only: never restore an authenticated user or study state from this cache.
export function readAccountDisplay(): AccountDisplay | null {
  try {
    const value = JSON.parse(localStorage.getItem(cacheKey) ?? "null");
    if (!value || typeof value.id !== "string" || !value.id || typeof value.name !== "string" ||
      (value.avatarUrl != null && typeof value.avatarUrl !== "string")) return null;
    return { id: value.id, name: value.name, avatarUrl: value.avatarUrl ?? null };
  } catch { return null; }
}

export function writeAccountDisplay(user: AccountDisplay) {
  try { localStorage.setItem(cacheKey, JSON.stringify({ id: user.id, name: user.name, avatarUrl: user.avatarUrl ?? null })); }
  catch { /* The app also works when browser storage is unavailable. */ }
}

export function clearAccountDisplay(userId?: string) {
  const id = userId ?? readAccountDisplay()?.id;
  try { localStorage.removeItem(cacheKey); } catch { /* Storage may be unavailable. */ }
  if (id) {
    try { localStorage.removeItem(`hihi-pro:${id}`); } catch { /* Storage may be unavailable. */ }
    try { sessionStorage.removeItem(`hihi-pro:${id}`); } catch { /* Remove the legacy snapshot too. */ }
  }
}
