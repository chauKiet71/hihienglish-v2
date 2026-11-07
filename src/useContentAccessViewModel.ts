import { useCallback, useEffect, useState } from "react";
import { appRequest } from "./lib/auth";
import type { ContentAccess } from "./lib/contentAccess";
export function useContentAccessViewModel(userId: string | undefined) {
  const [snapshot, setSnapshot] = useState<ContentAccess | null>(null);
  const [error, setError] = useState(false);
  const refresh = useCallback(async () => {
    try { const result = await appRequest<ContentAccess>("content-access"); setSnapshot(result); setError(false); return result; }
    catch (cause) { setSnapshot(null); setError(true); throw cause; }
  }, []);
  useEffect(() => {
    setSnapshot(null);
    const update = () => { void refresh().catch(() => {}); };
    update();
    const timer = window.setInterval(update, 15000);
    window.addEventListener("focus", update);
    window.addEventListener("storage", update);
    return () => { clearInterval(timer); window.removeEventListener("focus", update); window.removeEventListener("storage", update); };
  }, [userId, refresh]);
  return { snapshot, error, refresh };
}
