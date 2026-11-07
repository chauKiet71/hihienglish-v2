import { useState } from "react";
import { ArrowRight, Bookmark, ChevronDown, Eye, EyeOff, Play, RotateCcw, Search, Volume2 } from "lucide-react";
import type { Level, Sentence } from "../data/lessons";
import { FilterCombo } from "./FilterCombo";
import { speak } from "../lib/audio";
import type { SavedItem, SavedTopicGroup } from "../useSavedViewModel";
import type { useSavedViewModel } from "../useSavedViewModel";
import "./saved-page.css";

type Model = ReturnType<typeof useSavedViewModel>;

export function SavedPage({ model, onReview, onBrowseLessons, onNotify }: {
  model: Model;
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

      {model.filtered.length > 0 && <div className="saved-quick-review">
        <div className="saved-quick-icon" aria-hidden="true"><RotateCcw size={24} /></div>
        <div><strong>Ôn nhanh {model.quickReview.length} câu</strong></div>
        <button type="button" onClick={() => onReview(model.quickReview)}><Play size={17} fill="currentColor" aria-hidden="true" /> Bắt đầu ôn</button>
      </div>}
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
      <div className="saved-lesson-heading"><div><span>{lessonGroup.lesson.lessonNumber ? `BÀI ${String(lessonGroup.lesson.lessonNumber).padStart(2, "0")}` : "BÀI HỌC"}</span><h3>{lessonGroup.lesson.title}</h3></div></div>
      <div className="saved-quick-review saved-lesson-review">
        <div className="saved-quick-icon" aria-hidden="true"><RotateCcw size={24} /></div>
        <div><strong>Ôn nhanh {lessonGroup.items.length} câu</strong></div>
        <button type="button" onClick={() => onReview(lessonGroup.items.map(item => item.sentence))}><Play size={17} fill="currentColor" aria-hidden="true" /> Bắt đầu ôn</button>
      </div>
      <div className="saved-list">{visibleItems.map(item => <SavedCard key={item.sentence.id} item={item} onReview={onReview} onRemove={onRemove} onNotify={onNotify} />)}</div>
    </section>)}{group.count > visibleCount && <button type="button" className="saved-show-more" onClick={() => setVisibleCount(count => count + 20)}>Xem thêm {Math.min(20, group.count - visibleCount)} câu <ArrowRight size={15} /></button>}</div>}
  </details>;
}

function SavedCard({ item, onReview, onRemove, onNotify }: {
  item: SavedItem; onReview: (sentences: Sentence[]) => void; onRemove: (item: SavedItem) => void; onNotify: (message: string) => void;
}) {
  const [revealed, setRevealed] = useState(false);
  const sentence = item.sentence;
  function listen() {
    if (!speak(sentence.en, false, () => {}, () => onNotify("Chưa phát được giọng đọc. Hãy kiểm tra giọng tiếng Anh trên thiết bị."), sentence.id))
      onNotify("Trình duyệt này chưa hỗ trợ đọc văn bản.");
  }
  return <article className="saved-card">
    <div className="saved-card-meta"><span className={`level-badge ${item.lesson.color}`}>{item.lesson.level}</span><span>{item.locked ? "Nội dung Pro" : "Câu đã lưu"}</span><button type="button" className="icon-button saved-toggle" aria-label={`Bỏ lưu: ${sentence.vi}`} onClick={() => onRemove(item)}><Bookmark size={19} fill="currentColor" /></button></div>
    <h4>{sentence.vi}</h4>
    <button className="saved-reveal" type="button" disabled={item.locked} aria-expanded={revealed} onClick={() => setRevealed(current => !current)}>{revealed ? <EyeOff size={16} /> : <Eye size={16} />}{revealed ? "Ẩn đáp án" : "Hiện đáp án"}</button>
    {revealed && !item.locked && <div className="saved-answer"><p lang="en">{sentence.en}</p><details><summary>Giải thích cấu trúc <ChevronDown size={15} /></summary><p>{sentence.explanation}</p></details></div>}
    <div className="saved-card-actions"><button type="button" className="text-button" disabled={item.locked} onClick={listen}><Volume2 size={16} /> Nghe câu này</button><button type="button" className="text-button" onClick={() => onReview([sentence])}>Luyện lại <ArrowRight size={16} /></button></div>
  </article>;
}
