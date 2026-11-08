import { useRef, useState } from "react";
import type { Dispatch, SetStateAction } from "react";
import type { StudyState } from "./lib/storage";
import type { Sentence } from "./data/lessons";
import { appRequest } from "./lib/auth";

type Suggestion = { en: string; label: string; explanation: string };
export function useCustomSentencesViewModel(study: StudyState, setStudy: Dispatch<SetStateAction<StudyState>>) {
  const [open, setOpen] = useState(false);
  const [vi, setVi] = useState("");
  const [en, setEn] = useState("");
  const [explanation, setExplanation] = useState("");
  const [editing, setEditing] = useState<string | null>(null);
  const [suggestions, setSuggestions] = useState<Suggestion[]>([]);
  const [selected, setSelected] = useState(-1);
  const [busy, setBusy] = useState(false);
  const [error, setError] = useState("");
  const [message, setMessage] = useState("");
  const [addedSuccessfully, setAddedSuccessfully] = useState(false);
  const [query, setQuery] = useState("");
  const revision = useRef(0);
  function changeVi(value: string) { revision.current++; setVi(value); setSuggestions([]); setSelected(-1); setEn(""); setExplanation(""); setError(""); }
  function close() { revision.current++; setOpen(false); }
  function create() { changeVi(""); setEditing(null); setMessage(""); setOpen(true); }
  function edit(item: Sentence) { revision.current++; setEditing(item.id); setVi(item.vi); setEn(item.en); setExplanation(item.explanation); setSuggestions([]); setSelected(-1); setError(""); setOpen(true); }
  async function suggest() {
    const current = ++revision.current;
    setBusy(true); setError("");
    try { const result = await appRequest<{ suggestions: Suggestion[] }>("sentence-suggestions", { vi: vi.trim() });
      if (revision.current === current) { setSuggestions(result.suggestions); setSelected(-1); }
    } catch (cause) { if (revision.current === current) setError(cause instanceof Error ? cause.message : "Chưa tạo được gợi ý."); }
    finally { setBusy(false); }
  }
  function select(index: number) { const item = suggestions[index]; setSelected(index); setEn(item.en); setExplanation(item.explanation); }
  function save() {
    const items = study.customSentences ?? [];
    if (!vi.trim() || !en.trim()) { setError("Vui lòng nhập câu tiếng Việt và chọn hoặc nhập câu tiếng Anh."); return; }
    if (!editing && items.length >= 50) { setError("Bạn đã có 50 câu cá nhân. Hãy xóa bớt câu trước khi thêm."); return; }
    if (items.some(item => item.id !== editing && item.vi.toLowerCase().trim() === vi.toLowerCase().trim() && item.en.toLowerCase().trim() === en.toLowerCase().trim())) { setError("Câu này đã có trong bộ sưu tập."); return; }
    const item = { id: editing ?? `custom-${crypto.randomUUID()}`, vi: vi.trim(), en: en.trim(), explanation: "Câu cá nhân: luyện theo cách diễn đạt bạn đã chọn." };
    // A manually edited answer must not retain an explanation for a different sentence.
    if (suggestions[selected]?.en === en) item.explanation = explanation;
    setStudy(previous => ({ ...previous, customSentences: editing ? (previous.customSentences ?? []).map(entry => entry.id === editing ? item : entry) : [...(previous.customSentences ?? []), item], customCompleted: (previous.customCompleted ?? []).filter(id => id !== item.id), drafts: { ...previous.drafts, [item.id]: [] } }));
    close(); setMessage(editing ? "Đã cập nhật câu." : "");
    if (!editing) setAddedSuccessfully(true);
  }
  function remove(id: string) {
    setStudy(previous => { const drafts = { ...previous.drafts }; delete drafts[id]; return { ...previous, customSentences: (previous.customSentences ?? []).filter(item => item.id !== id), customCompleted: previous.customCompleted?.filter(item => item !== id), drafts }; });
    setMessage("Đã xóa câu cá nhân.");
  }
  const items = (study.customSentences ?? []).filter(item => `${item.vi} ${item.en}`.toLowerCase().includes(query.trim().toLowerCase()));
  return { open, vi, en, setEn, selected, suggestions, busy, error, message, query, setQuery, items, editing, create, edit, close, changeVi, suggest, select, save, remove, addedSuccessfully, dismissSuccess: () => setAddedSuccessfully(false) };
}
