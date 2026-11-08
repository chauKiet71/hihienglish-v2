import { useEffect, useState } from "react";
import type { AppUser } from "./lib/auth";
import { appRequest } from "./lib/auth";
import type { ProSubscription } from "./lib/pro";

type ProStatus = "loading" | "ready" | "error";

// Display-only snapshot; access to paid content is still checked by the server.
function cachedSubscription(userId: string): ProSubscription | null {
  try {
    const value = JSON.parse(localStorage.getItem(`hihi-pro:${userId}`) ?? sessionStorage.getItem(`hihi-pro:${userId}`) ?? "null");
    return value && typeof value.planName === "string" &&
      typeof value.startsAt === "string" && typeof value.endsAt === "string" &&
      Date.parse(value.endsAt) > Date.now() ? value : null;
  } catch { return null; }
}

export function useProStatusViewModel(user: AppUser | null, authChecked: boolean, displayUserId?: string) {
  const [result, setResult] = useState<{ userId: string | null; status: ProStatus; subscription: ProSubscription | null }>({
    userId: null, status: "ready", subscription: null,
  });
  const [reload, setReload] = useState(0);

  useEffect(() => {
    if (!user) {
      setResult({ userId: null, status: "ready", subscription: null });
      return;
    }
    let active = true;
    setResult(previous => ({
      userId: user.id, status: "loading",
      subscription: previous.userId === user.id ? previous.subscription : cachedSubscription(user.id),
    }));
    appRequest<{ subscription: ProSubscription | null }>("pro")
      .then(data => {
        if (!active) return;
        try { localStorage.setItem(`hihi-pro:${user.id}`, JSON.stringify(data.subscription)); } catch { /* Storage may be unavailable. */ }
        try { sessionStorage.removeItem(`hihi-pro:${user.id}`); } catch { /* Remove the legacy snapshot. */ }
        setResult({ userId: user.id, status: "ready", subscription: data.subscription });
      })
      .catch(() => { if (active) setResult(previous => ({ ...previous, status: "error" })); });
    return () => { active = false; };
  }, [user?.id, reload]);

  const visibleUserId = user?.id ?? displayUserId ?? null;
  const current = result.userId === visibleUserId;
  return {
    status: !authChecked || !current ? "loading" as ProStatus : result.status,
    subscription: current ? result.subscription : visibleUserId ? cachedSubscription(visibleUserId) : null,
    refresh: () => setReload(value => value + 1),
  };
}
