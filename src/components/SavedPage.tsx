import { useState } from "react";
import type { CSSProperties, PointerEvent } from "react";
import { ArrowRight, Bookmark, ChevronDown, Eye, EyeOff, Play, RotateCcw, Search, Volume2 } from "lucide-react";
import type { Level, Sentence } from "../data/lessons";
import { FilterCombo } from "./FilterCombo";
import { speak } from "../lib/audio";
import type { SavedItem, SavedTopicGroup } from "../useSavedViewModel";
import type { useSavedViewModel } from "../useSavedViewModel";
import "./saved-page.css";

type Model = ReturnType<typeof useSavedViewModel>;

export function SavedPage({ model, completedIds, onReview, onBrowseLessons, onNotify }: {
  model: Model;
  /** Ids of sentences the learner has completed; drives the "đã thuộc" meter on the review banner. */
  completedIds?: ReadonlySet<string>;
  onReview: (sentences: Sentence[]) => void;
  onBrowseLessons: () => void;
  onNotify: (message: string) => void;
}) {
  const [expanded, setExpanded] = useState<Record<string, boolean>>({});

  return <div className="page-enter saved-page saved-library">
    <div className="saved-library-heading">
      <div><h1>Câu đã lưu<span className="heading-dot">.</span></h1></div>
      <span className="saved-library-total">{model.total} câu</span>
    </div>

    {model.total > 0 && <>
      <div className="saved-library-search"><Search size={18} aria-hidden="true" /><input
        aria-label="Tìm câu đã lưu" placeholder="Tìm câu, chủ đề hoặc bài học…"
        value={model.query} onChange={event => model.setQuery(event.target.value)} /></div>
      <div className="saved-library-filters" aria-label="Lọc câu đã lưu">
        <FilterCombo label="Cấp độ" name="Lọc theo cấp độ" value={model.level} onChange={value => model.setLevel(value as Level | "")}
          options={[{ value: "", label: "Tất cả cấp độ" }, ...model.availableLevels.map(item => ({ value: item.id, label: `${item.id} · ${item.name}` }))]} />
        <FilterCombo label="Chủ đề" name="Lọc theo chủ đề" value={model.topic} disabled={!model.level} onChange={model.setTopic}
          options={[{ value: "", label: "Tất cả chủ đề" }, ...model.availableTopics.map(item => ({ value: item.key, label: item.name }))]} />
        <FilterCombo label="Bài học" name="Lọc theo bài học" value={model.lessonId} disabled={!model.topic} onChange={model.setLessonId}
          options={[{ value: "", label: "Tất cả bài học" }, ...model.availableLessons.map(item => ({ value: item.id, label: item.title }))]} />
        <FilterCombo label="Sắp xếp" name="Sắp xếp câu đã lưu" value={model.order} onChange={value => model.setOrder(value as "recent" | "path")}
          options={[{ value: "recent", label: "Mới lưu gần đây" }, { value: "path", label: "Theo lộ trình học" }]} />
      </div>

      {model.filtered.length > 0 && (() => {
        const learned = completedIds ? model.quickReview.filter(sentence => completedIds.has(sentence.id)).length : 0;
        return <div className="saved-quick-review">
          <div className="saved-quick-icon" aria-hidden="true"><RotateCcw size={24} /></div>
          <div>
            <strong>Ôn nhanh {model.quickReview.length} câu</strong>
            <p>Xáo thẻ, nghe rồi nói lại. Khoảng {Math.max(1, Math.round(model.quickReview.length / 2))} phút cho một lượt ôn.</p>
            {completedIds && <div className="fv-meter"><span><i style={{ "--p": Math.round(learned / model.quickReview.length * 100) } as CSSProperties} /></span>{learned}/{model.quickReview.length} câu đã thuộc</div>}
          </div>
          <button type="button" onClick={() => onReview(model.quickReview)}><Play size={17} fill="currentColor" aria-hidden="true" /> Bắt đầu ôn</button>
        </div>;
      })()}
    </>}

    {model.total === 0 ? <div className="saved-library-empty"><Bookmark size={29} aria-hidden="true" /><h2>Câu hay, giữ lại đây nhé!</h2><p>Nhấn “Lưu” khi luyện tập để xây dựng bộ sưu tập của riêng bạn.</p><button type="button" onClick={onBrowseLessons}>Khám phá bài học <ArrowRight size={17} /></button></div>
      : model.filtered.length === 0 ? <div className="saved-library-empty"><Search size={28} aria-hidden="true" /><h2>Không tìm thấy câu phù hợp</h2><p>Thử từ khóa khác hoặc xóa bộ lọc để xem lại các câu đã lưu.</p><button type="button" onClick={model.clearFilters}>Xóa bộ lọc <ArrowRight size={17} /></button></div>
      : <div className="saved-library-results">
        <div className="saved-library-results-head"><h2>Danh sách câu</h2><div><span>{model.filtered.length} / {model.total} câu</span>{model.hasFilters && <button type="button" onClick={model.clearFilters}>Xóa bộ lọc</button>}</div></div>
        {model.groups.map((group, index) => <TopicGroup key={group.key} group={group}
          open={expanded[group.key] ?? index === 0} onOpenChange={open => setExpanded(previous => ({ ...previous, [group.key]: open }))}
          onReview={onReview} onRemove={model.remove} onNotify={onNotify} />)}
      </div>}

    {model.undo && <div className="saved-undo" role="status"><span>Đã bỏ lưu: {model.undo.label}</span><button type="button" onClick={model.restore}>Hoàn tác</button></div>}
  </div>;
}

function TopicGroup({ group, open, onOpenChange, onReview, onRemove, onNotify }: {
  group: SavedTopicGroup; open: boolean; onOpenChange: (open: boolean) => void;
  onReview: (sentences: Sentence[]) => void; onRemove: (item: SavedItem) => void; onNotify: (message: string) => void;
}) {
  const [visibleCount, setVisibleCount] = useState(20);
  let remaining = visibleCount;
  const visibleLessons = group.lessons.flatMap(lessonGroup => {
    const visibleItems = lessonGroup.items.slice(0, Math.max(0, remaining));
    remaining -= visibleItems.length;
    return visibleItems.length ? [{ lessonGroup, visibleItems }] : [];
  });
  return <details className="saved-topic-group" open={open} onToggle={event => onOpenChange(event.currentTarget.open)}>
    <summary><span className="saved-topic-level">{group.level}</span><span className="saved-topic-name">{group.topic}</span><span className="saved-topic-count">{group.count} câu</span><ChevronDown size={18} aria-hidden="true" /></summary>
    {open && <div className="saved-topic-content">{visibleLessons.map(({ lessonGroup, visibleItems }) => <section className="saved-lesson-group" key={lessonGroup.lesson.id} aria-label={lessonGroup.lesson.title}>
      <div className="saved-lesson-heading">
        <div><span>{lessonGroup.lesson.lessonNumber ? `BÀI ${String(lessonGroup.lesson.lessonNumber).padStart(2, "0")}` : "BÀI HỌC"}</span><h3>{lessonGroup.lesson.title}</h3></div>
        <button type="button" className="fv-lesson-review" onClick={() => onReview(lessonGroup.items.map(item => item.sentence))}><RotateCcw size={16} aria-hidden="true" />Ôn {lessonGroup.items.length} câu của bài</button>
      </div>
      <div className="saved-list">{visibleItems.map((item, index) => <SavedCard key={item.sentence.id} item={item} index={index} onReview={onReview} onRemove={onRemove} onNotify={onNotify} />)}</div>
    </section>)}{group.count > visibleCount && <button type="button" className="saved-show-more" onClick={() => setVisibleCount(count => count + 20)}>Xem thêm {Math.min(20, group.count - visibleCount)} câu <ArrowRight size={15} /></button>}</div>}
  </details>;
}

/**
 * A sentence card that flips in 3D to show the English answer on its back.
 * The back face only mounts while revealed, so the answer never sits in the DOM beforehand.
 * The unsave button lives outside the flipping part so it stays clickable on both sides.
 */
function SavedCard({ item, index, onReview, onRemove, onNotify }: {
  item: SavedItem; index: number; onReview: (sentences: Sentence[]) => void; onRemove: (item: SavedItem) => void; onNotify: (message: string) => void;
}) {
  const [revealed, setRevealed] = useState(false);
  const [playing, setPlaying] = useState(false);
  const sentence = item.sentence;
  function listen() {
    const stop = () => setPlaying(false);
    const started = speak(sentence.en, false, stop, () => { stop(); onNotify("Chưa phát được giọng đọc. Hãy kiểm tra giọng tiếng Anh trên thiết bị."); }, sentence.id);
    if (started) setPlaying(true);
    else onNotify("Trình duyệt này chưa hỗ trợ đọc văn bản.");
  }
  // Small tilt toward the mouse; touch and keyboard leave the card flat.
  function tilt(event: PointerEvent<HTMLElement>) {
    if (event.pointerType !== "mouse") return;
    const box = event.currentTarget.getBoundingClientRect();
    event.currentTarget.style.setProperty("--ty", `${(((event.clientX - box.left) / box.width - 0.5) * 10).toFixed(2)}deg`);
    event.currentTarget.style.setProperty("--tx", `${((0.5 - (event.clientY - box.top) / box.height) * 8).toFixed(2)}deg`);
  }
  function flatten(event: PointerEvent<HTMLElement>) {
    event.currentTarget.style.removeProperty("--tx");
    event.currentTarget.style.removeProperty("--ty");
  }
  const actions = <div className="saved-card-actions">
    <button type="button" className={`text-button${playing ? " is-playing" : ""}`} disabled={item.locked} onClick={listen}><Volume2 size={16} /> Nghe câu này<span className="fv-wave" aria-hidden="true"><i /><i /><i /><i /><i /></span></button>
    <button type="button" className="text-button" onClick={() => onReview([sentence])}>Luyện lại <ArrowRight size={16} /></button>
  </div>;
  return <article className={`saved-card${revealed ? " is-flipped" : ""}`} style={{ "--i": index } as CSSProperties} onPointerMove={tilt} onPointerLeave={flatten}>
    <button type="button" className="icon-button saved-toggle" aria-label={`Bỏ lưu: ${sentence.vi}`} onClick={() => onRemove(item)}><Bookmark size={19} fill="currentColor" /></button>
    <div className="fv-card-inner">
      <div className="fv-face">
        <div className="saved-card-meta"><span className={`level-badge ${item.lesson.color}`}>{item.lesson.level}</span><span>{item.locked ? "Nội dung Pro" : "Câu đã lưu"}</span></div>
        <h4>{sentence.vi}</h4>
        <button className="saved-reveal" type="button" disabled={item.locked} aria-expanded={revealed} onClick={() => setRevealed(true)}><Eye size={16} />Hiện đáp án</button>
        {!revealed && actions}
      </div>
      {revealed && !item.locked && <div className="fv-face is-back">
        <div className="saved-card-meta"><span className="level-badge">EN</span><span>Đáp án</span></div>
        <h4 lang="en">{sentence.en}</h4>
        <div className="saved-answer"><details><summary>Giải thích cấu trúc <ChevronDown size={15} /></summary><p>{sentence.explanation}</p></details></div>
        <button className="saved-reveal" type="button" aria-expanded={revealed} onClick={() => setRevealed(false)}><EyeOff size={16} />Ẩn đáp án</button>
        {actions}
      </div>}
    </div>
  </article>;
}
