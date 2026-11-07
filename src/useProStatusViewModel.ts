import { useEffect, useState } from "react";
import type { AppUser } from "./lib/auth";
import { appRequest } from "./lib/auth";
import type { ProSubscription } from "./lib/pro";

type ProStatus = "loading" | "ready" | "error";

export function useProStatusViewModel(user: AppUser | null, authChecked: boolean) {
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
    setResult({ userId: user.id, status: "loading", subscription: null });
    appRequest<{ subscription: ProSubscription | null }>("pro")
      .then(data => { if (active) setResult({ userId: user.id, status: "ready", subscription: data.subscription }); })
      .catch(() => { if (active) setResult({ userId: user.id, status: "error", subscription: null }); });
    return () => { active = false; };
  }, [user?.id, reload]);

  const current = result.userId === (user?.id ?? null);
  return {
    status: !authChecked || !current ? "loading" as ProStatus : result.status,
    subscription: current ? result.subscription : null,
    refresh: () => setReload(value => value + 1),
  };
}
