import { useEffect, useState } from "react";
import type { ProPlan } from "./lib/pro";

export function useUpgradeViewModel() {
  const [plans, setPlans] = useState<ProPlan[]>([]);
  const [status, setStatus] = useState<"loading" | "ready" | "error">("loading");
  const [reload, setReload] = useState(0);
  const [selectedId, setSelectedId] = useState<string | null>(null);

  useEffect(() => {
    const controller = new AbortController();
    setStatus("loading");
    fetch("/api/plans", { signal: controller.signal })
      .then(async response => {
        if (!response.ok) throw new Error("Cannot load Pro plans");
        return response.json() as Promise<{ plans: ProPlan[] }>;
      })
      .then(data => {
        if (controller.signal.aborted) return;
        const available = Array.isArray(data.plans) ? data.plans : [];
        setPlans(available);
        setSelectedId(current => available.some(plan => plan.id === current) ? current : available[0]?.id ?? null);
        setStatus("ready");
      })
      .catch(() => { if (!controller.signal.aborted) setStatus("error"); });
    return () => controller.abort();
  }, [reload]);

  return {
    plans, status, selectedPlan: plans.find(plan => plan.id === selectedId) ?? null,
    selectedId, setSelectedId,
    retry: () => setReload(current => current + 1),
  };
}
