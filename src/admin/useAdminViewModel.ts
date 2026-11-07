import { groupLessons } from "./groupLessons";
import { useEffect, useMemo, useState } from "react";
import type React from "react";
import { lessons } from "../data/lessons";

export type Section = "overview" | "users" | "plans" | "payments" | "content";
export const durationLimits = { day: 3650, month: 120, year: 10 } as const;
export type DurationUnit = keyof typeof durationLimits;
export type Plan = { id: string; name: string; durationValue: number; durationUnit: DurationUnit; price: number; discount: number; active: boolean };
type Draft = { plans: Plan[]; access: Record<string, "free" | "pro"> };
type RemoteData = Draft & { overview: { users: number; pro_users: number; revenue: string }; users: { id: string; email: string; display_name: string; disabled_at: string | null; created_at: string }[]; payments: { id: string; amount_vnd: string; status: string; created_at: string; paid_at: string | null; email: string; display_name: string; plan_name: string | null }[] };
const KEY = "hihi-admin-draft-v1";
const initial: Draft = {
  plans: [
    { id: "month-1", name: "Pro 1 tháng", durationValue: 1, durationUnit: "month", price: 0, discount: 0, active: false },
    { id: "month-6", name: "Pro 6 tháng", durationValue: 6, durationUnit: "month", price: 0, discount: 0, active: false },
    { id: "month-12", name: "Pro 1 năm", durationValue: 1, durationUnit: "year", price: 0, discount: 0, active: false },
  ],
  access: {},
};
function load(): Draft {
  try {
    const value = JSON.parse(localStorage.getItem(KEY) || "null") as Draft | null;
    if (value && Array.isArray(value.plans) && value.access && typeof value.access === "object") {
      const access: Draft["access"] = {};
      for (const [id, tier] of Object.entries(value.access)) {
        if (tier === "free" || tier === "pro") access[id] = tier;
        else if ((tier as string) === "vip") access[id] = "pro";
      }
      return {
        plans: value.plans.map(plan => {
          const legacy = plan as Plan & { months?: number };
          const durationUnit: DurationUnit = Object.hasOwn(durationLimits, legacy.durationUnit)
            ? legacy.durationUnit : "month";
          const durationValue = Number.isInteger(legacy.durationValue)
            ? legacy.durationValue : Number.isInteger(legacy.months) ? legacy.months! : 1;
          const normalized = { ...plan, durationValue, durationUnit,
            name: typeof plan.name === "string" ? plan.name.replace(/VIP/gi, "Pro") : plan.name };
          delete (normalized as Plan & { months?: number }).months;
          return normalized;
        }),
        access,
      };
    }
  } catch { /* Use a clean draft if storage is unavailable. */ }
  return initial;
}

export function useAdminViewModel() {
  const [section, setSection] = useState<Section>("overview");
  const [draft, setDraft] = useState<Draft>(load);
  const [query, setQuery] = useState("");
  const [level, setLevel] = useState("all");
  const [expanded, setExpanded] = useState<string | null>(null);
  const [editing, setEditing] = useState<Plan | null>(null);
  const [sidebarOpen, setSidebarOpen] = useState(false);
  const [notice, setNotice] = useState("");
  const [storageFailed, setStorageFailed] = useState(false);
  const [mode, setMode] = useState<"checking" | "preview" | "login" | "ready">("checking");
  const [remote, setRemote] = useState<RemoteData | null>(null);
  const [email, setEmail] = useState("");
  const [password, setPassword] = useState("");
  const [loginError, setLoginError] = useState("");

  useEffect(() => { document.title = "Quản trị · Hihi English"; }, []);
  useEffect(() => {
    let cancelled = false;
    (async () => {
      try {
        const health = await fetch("/api/health");
        if (!health.ok || !(await health.json()).ok) throw new Error("Offline");
        const me = await fetch("/api/admin/me");
        if (!me.ok) { if (!cancelled) setMode("login"); return; }
        const data = await fetch("/api/admin/data");
        if (!data.ok) throw new Error("Could not load admin data");
        if (!cancelled) { setRemote(await data.json()); setMode("ready"); }
      } catch { if (!cancelled) setMode("preview"); }
    })();
    return () => { cancelled = true; };
  }, []);
  useEffect(() => {
    if (mode !== "preview") return;
    try { localStorage.setItem(KEY, JSON.stringify(draft)); setStorageFailed(false); }
    catch { setStorageFailed(true); }
  }, [draft, mode]);
  useEffect(() => { if (!notice) return; const timer = setTimeout(() => setNotice(""), 3500); return () => clearTimeout(timer); }, [notice]);
  useEffect(() => {
    if (!editing) return;
    const onKeyDown = (event: KeyboardEvent) => { if (event.key === "Escape") setEditing(null); };
    window.addEventListener("keydown", onKeyDown);
    return () => window.removeEventListener("keydown", onKeyDown);
  }, [editing]);

  const filteredLessons = useMemo(() => lessons.filter(item =>
    (level === "all" || item.level === level) &&
    `${item.topic ?? ""} ${item.title} ${item.subtitle} ${item.grammar} ${item.sentences.map(s => s.vi + s.en).join(" ")}`.toLocaleLowerCase("vi").includes(query.toLocaleLowerCase("vi"))
  ), [level, query]);
  const topicGroups = useMemo(() => groupLessons(filteredLessons), [filteredLessons]);
  const source = remote || draft;
  const restricted = Object.values(source.access).filter(value => value === "pro").length;

  async function refresh() { const response = await fetch("/api/admin/data"); if (!response.ok) throw new Error("Không thể tải dữ liệu"); setRemote(await response.json()); }
  async function post(path: string, value: unknown) { const response = await fetch(path, { method: "POST", headers: { "Content-Type": "application/json" }, body: JSON.stringify(value) }); if (!response.ok) throw new Error((await response.json()).error || "Không thể lưu dữ liệu"); await refresh(); }
  async function login(event: React.FormEvent<HTMLFormElement>) { event.preventDefault(); setLoginError(""); try { const response = await fetch("/api/admin/login", { method: "POST", headers: { "Content-Type": "application/json" }, body: JSON.stringify({ email, password }) }); if (!response.ok) throw new Error((await response.json()).error || "Không thể đăng nhập"); setPassword(""); await refresh(); setMode("ready"); } catch (cause) { setLoginError(cause instanceof Error ? cause.message : "Không thể đăng nhập"); } }

  function select(id: Section) { setSection(id); setSidebarOpen(false); setQuery(""); }
  async function setAccess(id: string, value: "free" | "pro" | "inherit") { try { if (mode === "ready") await post("/api/admin/access", { id, access: value }); else setDraft(current => { const access = { ...current.access }; if (value === "inherit") delete access[id]; else access[id] = value; return { ...current, access }; }); if (mode === "ready") { try { localStorage.setItem("hihi-content-access-updated", String(Date.now())); } catch {} } setNotice(mode === "ready" ? "Đã lưu trên Neon." : "Đã lưu vào bản nháp trên trình duyệt."); } catch (cause) { setNotice(cause instanceof Error ? cause.message : "Không thể lưu"); } }
  async function savePlan(event: React.FormEvent<HTMLFormElement>) {
    event.preventDefault();
    if (!editing) return;
    const clean = { ...editing, name: editing.name.trim(), price: Math.max(0, editing.price), discount: Math.min(100, Math.max(0, editing.discount)) };
    if (!clean.name || !Number.isInteger(clean.durationValue) || clean.durationValue < 1 ||
        clean.durationValue > durationLimits[clean.durationUnit]) return;
    try { if (mode === "ready") await post("/api/admin/plans", clean); else setDraft(current => ({ ...current, plans: current.plans.some(item => item.id === clean.id) ? current.plans.map(item => item.id === clean.id ? clean : item) : [...current.plans, clean] })); setEditing(null); setNotice(mode === "ready" ? "Đã lưu gói trên Neon." : "Đã lưu gói vào bản nháp."); } catch (cause) { setNotice(cause instanceof Error ? cause.message : "Không thể lưu gói"); }
  }
  async function removePlan(plan: Plan) {
    if (!window.confirm(`${mode === "ready" ? "Lưu trữ" : "Xóa"} gói “${plan.name}”?`)) return;
    try { if (mode === "ready") await post("/api/admin/plans/archive", { id: plan.id }); else setDraft(current => ({ ...current, plans: current.plans.filter(item => item.id !== plan.id) })); setNotice(mode === "ready" ? "Đã lưu trữ gói." : "Đã xóa gói nháp."); } catch (cause) { setNotice(cause instanceof Error ? cause.message : "Không thể lưu trữ gói"); }
  }

  async function logout() {
    await fetch("/api/admin/logout", { method: "POST" });
    setRemote(null);
    setMode("login");
  }

  return {
    section, setSection, draft, setDraft, query, setQuery, level, setLevel,
    expanded, setExpanded, editing, setEditing, sidebarOpen, setSidebarOpen,
    notice, storageFailed, mode, setMode, remote, setRemote, email, setEmail,
    password, setPassword, loginError, filteredLessons, topicGroups, source, restricted,
    login, logout, select, setAccess, savePlan, removePlan,
  };
}
