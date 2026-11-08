import { useState } from "react";
import type { Dispatch, SetStateAction } from "react";
import { BookMarked, PencilLine, Plus } from "lucide-react";
import type { StudyState } from "../lib/storage";
import type { Sentence } from "../data/lessons";
import type { useSavedViewModel } from "../useSavedViewModel";
import { useCustomSentencesViewModel } from "../useCustomSentencesViewModel";
import { CustomSentences } from "./CustomSentences";
import { SavedPage } from "./SavedPage";
import { SentenceAddedDialog } from "./SentenceAddedDialog";
import "./favorites-page.css";

export function FavoritesPage({ study, setStudy, model, onReview, onBrowseLessons, onNotify }: {
  study: StudyState;
  setStudy: Dispatch<SetStateAction<StudyState>>;
  model: ReturnType<typeof useSavedViewModel>;
  onReview: (items: Sentence[]) => void;
  onBrowseLessons: () => void;
  onNotify: (message: string) => void;
}) {
  const [tab, setTab] = useState<"saved" | "custom">("saved");
  const custom = useCustomSentencesViewModel(study, setStudy);
  return <div className="favorites-page page-enter">
    {custom.addedSuccessfully && <SentenceAddedDialog onClose={custom.dismissSuccess}/>}
    <header className="favorites-heading">
      <div><h1>Câu yêu thích</h1><p>Lưu lại những câu bạn muốn nhớ và luyện lại bất cứ lúc nào.</p></div>
      <button type="button" className="favorites-add" onClick={() => { setTab("custom"); custom.create(); }}><Plus size={17} aria-hidden="true"/> Thêm câu của tôi</button>
    </header>
    <div className="favorites-tabs" role="tablist" aria-label="Loại câu yêu thích">
      {(["saved", "custom"] as const).map(value => <button type="button" role="tab" id={`favorites-tab-${value}`} aria-controls={`favorites-panel-${value}`} aria-selected={tab === value} tabIndex={tab === value ? 0 : -1} key={value} onClick={() => setTab(value)}
        onKeyDown={event => { if (!["ArrowLeft", "ArrowRight", "Home", "End"].includes(event.key)) return; event.preventDefault(); const next = event.key === "Home" ? "saved" : event.key === "End" ? "custom" : value === "saved" ? "custom" : "saved"; setTab(next); document.getElementById(`favorites-tab-${next}`)?.focus(); }}>
        {value === "saved" ? <BookMarked size={17} aria-hidden="true"/> : <PencilLine size={17} aria-hidden="true"/>}
        {value === "saved" ? "Câu đã lưu" : "Câu của tôi"}
        <span className="favorites-tab-count">{value === "saved" ? model.total : `${study.customSentences?.length ?? 0}/50`}</span>
      </button>)}
    </div>
    <div id="favorites-panel-saved" role="tabpanel" aria-labelledby="favorites-tab-saved" hidden={tab !== "saved"}>
      <SavedPage model={model} onReview={onReview} onBrowseLessons={onBrowseLessons} onNotify={onNotify}/>
    </div>
    <div id="favorites-panel-custom" role="tabpanel" aria-labelledby="favorites-tab-custom" hidden={tab !== "custom"}>
      <CustomSentences model={custom} study={study} onReview={onReview}/>
      {!study.customSentences?.length && !custom.open && <div className="favorites-personal-empty"><PencilLine size={28} aria-hidden="true"/><h2>Những câu chuyện của riêng bạn</h2><p>Thêm một câu bạn muốn nói và bắt đầu luyện tập.</p><button type="button" className="favorites-add" onClick={custom.create}><Plus size={17}/> Thêm câu đầu tiên</button></div>}
    </div>
  </div>;
}
