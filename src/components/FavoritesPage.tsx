import { useLayoutEffect, useMemo, useRef, useState } from "react";
import type { CSSProperties, Dispatch, SetStateAction } from "react";
import { BookMarked, Bookmark, Layers, PencilLine, Plus, RotateCcw, Save, Sparkle, Volume2 } from "lucide-react";
import type { StudyState } from "../lib/storage";
import type { Sentence } from "../data/lessons";
import type { useSavedViewModel } from "../useSavedViewModel";
import { useCustomSentencesViewModel } from "../useCustomSentencesViewModel";
import { CustomSentences } from "./CustomSentences";
import { SavedPage } from "./SavedPage";
import { SentenceAddedDialog } from "./SentenceAddedDialog";
import { Slab3D } from "./Slab3D";
import { useSceneParallax } from "./useSceneParallax";
import "./favorites-3d.css";

const HERO_PARALLAX = { baseX: 12, baseY: -14, rangeX: 16, rangeY: 28 };
const TITLE_WORDS = ["Câu", "yêu", "thích"];
const PREVIEW_FALLBACK = ["Câu bạn lưu sẽ hiện ở đây.", "Nhấn “Lưu” khi luyện tập.", "Lật thẻ để xem đáp án."];
/** Position, float timing and entrance delay of the three mini cards in the hero scene. */
const MINI_CARDS = [
  { className: "is-2", enter: ".35s", bob: { "--dur": "5.6s", "--amp": "-12px", "--rz0": "-6deg", "--rz1": "-2deg", "--delay": "-2s" } },
  { className: "is-1", enter: ".5s", bob: { "--dur": "4.8s", "--amp": "-16px", "--rz0": "5deg", "--rz1": "9deg", "--delay": "-1s" } },
  { className: "is-3", enter: ".65s", bob: { "--dur": "6.2s", "--amp": "-10px", "--rz0": "-3deg", "--rz1": "3deg", "--delay": "-3s" } },
];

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
  const heroRef = useRef<HTMLElement>(null);
  const rigRef = useRef<HTMLDivElement>(null);
  const tabsRef = useRef<HTMLDivElement>(null);
  useSceneParallax(heroRef, rigRef, HERO_PARALLAX);

  const customCount = study.customSentences?.length ?? 0;

  // Slide the tab indicator under the selected tab; re-measured on resize and when the counts change width.
  useLayoutEffect(() => {
    const list = tabsRef.current;
    if (!list) return;
    const place = () => {
      const active = list.querySelector<HTMLElement>('[role="tab"][aria-selected="true"]');
      if (!active) return;
      list.style.setProperty("--x", `${active.offsetLeft}px`);
      list.style.setProperty("--w", `${active.offsetWidth}px`);
    };
    place();
    window.addEventListener("resize", place);
    return () => window.removeEventListener("resize", place);
  }, [tab, model.total, customCount]);

  const completedIds = useMemo(() => new Set(study.completed), [study.completed]);
  const lessonCount = model.groups.reduce((sum, group) => sum + group.lessons.length, 0);
  const previews = model.filtered.slice(0, 3).map(item => ({ level: item.lesson.level as string, text: item.sentence.vi }));
  while (previews.length < 3) previews.push({ level: "A1", text: PREVIEW_FALLBACK[previews.length] });

  return <div className="favorites-page page-enter">
    {custom.addedSuccessfully && <SentenceAddedDialog onClose={custom.dismissSuccess}/>}

    <section className="fv-hero" ref={heroRef} aria-labelledby="favorites-title">
      <div className="fv-copy">
        <span className="fv-kicker"><span><Bookmark size={13} aria-hidden="true"/></span>BỘ SƯU TẬP CỦA BẠN</span>
        <h1 id="favorites-title">{TITLE_WORDS.map((word, index) => <span key={word}><span className="h3d-w" style={{ animationDelay: `${0.1 + index * 0.1}s` }}>{word}</span>{index < TITLE_WORDS.length - 1 ? " " : ""}</span>)}</h1>
        <p className="fv-desc">Lưu lại những câu bạn muốn nhớ và luyện lại bất cứ lúc nào. Lật thẻ để xem đáp án, nghe lại và ôn theo từng bài.</p>
        <div className="fv-stats">
          <span className="fv-stat is-green"><span><Save size={16} aria-hidden="true"/></span><b>{model.total}</b>&nbsp;câu đã lưu</span>
          <span className="fv-stat is-gold"><span><PencilLine size={16} aria-hidden="true"/></span><b>{customCount}</b>/50 câu của tôi</span>
          <span className="fv-stat is-lilac"><span><Layers size={16} aria-hidden="true"/></span><b>{lessonCount}</b>&nbsp;bài học</span>
        </div>
        <div className="fv-cta-row">
          <button type="button" className="fv-cta favorites-add" aria-label="Thêm câu của tôi" onClick={() => { setTab("custom"); custom.create(); }}>
            <span>Thêm câu của tôi<small>Tự viết câu muốn luyện</small></span><i><Plus size={18} aria-hidden="true"/></i>
          </button>
          {model.quickReview.length > 0 && <button type="button" className="fv-soft" onClick={() => onReview(model.quickReview)}><RotateCcw size={18} aria-hidden="true"/>Ôn nhanh {model.quickReview.length} câu</button>}
        </div>
      </div>

      <div className="fv-scene" aria-hidden="true">
        <span className="fv-ring" style={{ "--d": ".5s" } as CSSProperties}/><span className="fv-ring" style={{ "--d": "2.2s" } as CSSProperties}/>
        <div className="fv-pedestal"/>
        <div className="h3d-rig" ref={rigRef}>
          {MINI_CARDS.map((card, index) => <div key={card.className} className={`h3d-obj fv-mini fv-enter ${card.className}`} style={{ "--d": card.enter } as CSSProperties}>
            <div className="h3d-bob" style={card.bob as CSSProperties}>
              <Slab3D depth={10} side="#d7e2dc">
                <span className="fv-mini-tag"><i>{previews[index].level}</i>CÂU ĐÃ LƯU</span>
                <span className="fv-mini-txt">{previews[index].text}</span>
                <span className="fv-mini-bar"/>
                <Bookmark className="fv-mini-bmk" fill="currentColor" strokeWidth={0}/>
              </Slab3D>
            </div>
          </div>)}
          <div className="h3d-obj fv-bm fv-enter" style={{ "--d": ".15s" } as CSSProperties}>
            <div className="h3d-bob" style={{ "--dur": "5s", "--amp": "-14px" } as CSSProperties}>
              <div className="fv-bm-wob">
                <Slab3D depth={26} side="#12523b"><Bookmark strokeWidth={1.7}/></Slab3D>
                <span className="fv-bm-count">{model.total}</span>
              </div>
            </div>
          </div>
          <div className="h3d-obj fv-speaker fv-enter" style={{ "--d": ".8s" } as CSSProperties}>
            <div className="h3d-bob" style={{ "--dur": "4.4s", "--amp": "-10px", "--delay": "-.6s" } as CSSProperties}>
              <span className="fv-speaker-wave"/><span className="fv-speaker-wave" style={{ "--d": "1.2s" } as CSSProperties}/>
              <Slab3D depth={12} side="#c98a0c"><Volume2 size={30}/></Slab3D>
            </div>
          </div>
          <span className="h3d-spark" style={{ left: -250, top: -150, width: 18, height: 18 }}><Sparkle fill="currentColor" strokeWidth={0}/></span>
          <span className="h3d-spark is-lilac" style={{ left: 170, top: -170, width: 14, height: 14, animationDelay: "-1s" }}><Sparkle fill="currentColor" strokeWidth={0}/></span>
          <span className="h3d-spark" style={{ left: 210, top: -40, width: 22, height: 22, animationDelay: "-1.7s" }}><Sparkle fill="currentColor" strokeWidth={0}/></span>
          <span className="h3d-spark is-green" style={{ left: -220, top: 60, width: 12, height: 12, animationDelay: "-.4s" }}><Sparkle fill="currentColor" strokeWidth={0}/></span>
        </div>
      </div>
    </section>

    <div className="fv-tabs" role="tablist" aria-label="Loại câu yêu thích" ref={tabsRef}>
      <span className="fv-tabs-ind" aria-hidden="true"/>
      {(["saved", "custom"] as const).map(value => <button type="button" role="tab" id={`favorites-tab-${value}`} aria-controls={`favorites-panel-${value}`} aria-selected={tab === value} tabIndex={tab === value ? 0 : -1} key={value} onClick={() => setTab(value)}
        onKeyDown={event => { if (!["ArrowLeft", "ArrowRight", "Home", "End"].includes(event.key)) return; event.preventDefault(); const next = event.key === "Home" ? "saved" : event.key === "End" ? "custom" : value === "saved" ? "custom" : "saved"; setTab(next); document.getElementById(`favorites-tab-${next}`)?.focus(); }}>
        {value === "saved" ? <BookMarked size={18} aria-hidden="true"/> : <PencilLine size={18} aria-hidden="true"/>}
        {value === "saved" ? "Câu đã lưu" : "Câu của tôi"}
        <span className="favorites-tab-count">{value === "saved" ? model.total : `${customCount}/50`}</span>
      </button>)}
    </div>
    <div id="favorites-panel-saved" role="tabpanel" aria-labelledby="favorites-tab-saved" hidden={tab !== "saved"}>
      <SavedPage model={model} completedIds={completedIds} onReview={onReview} onBrowseLessons={onBrowseLessons} onNotify={onNotify}/>
    </div>
    <div id="favorites-panel-custom" role="tabpanel" aria-labelledby="favorites-tab-custom" hidden={tab !== "custom"}>
      {customCount > 0 && <div className="fv-mine-note"><span><PencilLine size={20} aria-hidden="true"/></span><span><strong>Bạn còn {Math.max(0, 50 - customCount)} chỗ trống</strong><small>Viết câu bạn hay dùng, hệ thống sẽ gợi ý cách diễn đạt và đọc cho bạn.</small></span></div>}
      <CustomSentences model={custom} study={study} onReview={onReview}/>
      {!customCount && !custom.open && <div className="favorites-personal-empty"><PencilLine size={28} aria-hidden="true"/><h2>Những câu chuyện của riêng bạn</h2><p>Thêm một câu bạn muốn nói và bắt đầu luyện tập.</p><button type="button" className="fv-cta favorites-add" onClick={custom.create}><span>Thêm câu đầu tiên</span><i><Plus size={18} aria-hidden="true"/></i></button></div>}
    </div>
  </div>;
}
