import { Plus, Sparkles, Volume2, Pencil, Trash2, ArrowRight, Play, RotateCcw } from "lucide-react";
import type { StudyState } from "../lib/storage";
import type { Sentence } from "../data/lessons";
import type { useCustomSentencesViewModel } from "../useCustomSentencesViewModel";
import { speak } from "../lib/audio";
import "./custom-sentences.css";
import "./saved-page.css";

export function CustomSentences({ study, model: vm, onReview }: { study: StudyState; model: ReturnType<typeof useCustomSentencesViewModel>; onReview: (items: Sentence[]) => void }) {
  return <section className="custom-library" aria-label="Câu của tôi">
    {vm.message && <p role="status">{vm.message}</p>}
    {vm.open && <form className="custom-editor" onSubmit={event => { event.preventDefault(); vm.save(); }}>
      <div className="custom-editor-heading"><h3>{vm.editing ? "Chỉnh sửa câu" : "Bạn muốn nói điều gì?"}</h3><button type="button" className="text-button" onClick={vm.close}>Đóng</button></div>
      <label htmlFor="custom-vi">Câu tiếng Việt</label><textarea id="custom-vi" maxLength={500} required value={vm.vi} onChange={event => vm.changeVi(event.target.value)} placeholder="Ví dụ: Tôi muốn đặt một bàn cho hai người." />
      <button className="secondary-button" type="button" disabled={vm.busy || vm.vi.trim().length < 2} onClick={vm.suggest}><Sparkles size={17}/>{vm.busy ? "Đang tìm cách diễn đạt…" : vm.suggestions.length ? "Gợi ý lại" : "Gợi ý 3 câu tiếng Anh"}</button>
      {vm.busy && <p role="status">Đang tạo gợi ý cho câu của bạn…</p>}
      {vm.error && <p className="custom-error" role="alert">{vm.error}</p>}
      {vm.suggestions.length > 0 && <fieldset className="custom-options"><legend>Chọn một cách diễn đạt</legend>{vm.suggestions.map((item, index) => <label className={vm.selected === index ? "selected" : ""} key={item.en}><input type="radio" name="suggestion" checked={vm.selected === index} onChange={() => vm.select(index)}/><span><small>{item.label}</small><strong lang="en">{item.en}</strong><span>{item.explanation}</span></span></label>)}</fieldset>}
      <label htmlFor="custom-en">Câu tiếng Anh đã chọn · có thể tự nhập hoặc chỉnh sửa</label><textarea id="custom-en" lang="en" required maxLength={500} value={vm.en} onChange={event => vm.setEn(event.target.value)} placeholder="Nhập câu tiếng Anh hoặc chọn một gợi ý ở trên…"/>
      <div className="custom-footer"><span>Kiểm tra lại ý nghĩa trước khi lưu.</span><button className="primary-button" type="submit" disabled={vm.busy}>{vm.editing ? "Lưu thay đổi" : "Thêm vào Yêu thích"}<Plus size={17}/></button></div>
    </form>}
    {!!study.customSentences?.length && <><label className="custom-search"><span className="sr-only">Tìm trong câu của tôi</span><input value={vm.query} onChange={event => vm.setQuery(event.target.value)} placeholder="Tìm câu tiếng Việt..."/></label>
      {vm.items.length > 0 ? <><div className="saved-quick-review custom-quick-review"><div className="saved-quick-icon" aria-hidden="true"><RotateCcw size={24}/></div><div><strong>Ôn nhanh {vm.items.length} câu</strong><p>Nghe rồi nói lại những câu bạn tự viết. Khoảng {Math.max(1, Math.round(vm.items.length / 2))} phút cho một lượt ôn.</p></div><button type="button" onClick={() => onReview(vm.items)}><Play size={17} fill="currentColor" aria-hidden="true"/> Bắt đầu ôn</button></div><div className="custom-cards">{vm.items.map(item => <article key={item.id}><div className="custom-card-top"><small>CÂU CỦA TÔI</small><div><button type="button" aria-label={`Sửa câu: ${item.vi}`} onClick={() => vm.edit(item)}><Pencil size={17}/></button><button type="button" aria-label={`Xóa câu: ${item.vi}`} onClick={() => { if(window.confirm("Xóa câu này khỏi Câu của tôi?")) vm.remove(item.id); }}><Trash2 size={17}/></button></div></div><h3>{item.vi}</h3><details><summary>Hiện câu tiếng Anh</summary><p lang="en">{item.en}</p><p>{item.explanation}</p></details><div className="custom-card-actions"><button type="button" onClick={() => { if(!speak(item.en, false, () => {}, () => {})) window.alert("Thiết bị chưa hỗ trợ giọng đọc tiếng Anh."); }}><Volume2 size={16}/> Nghe</button><button type="button" onClick={() => onReview([item])}>Luyện lại <ArrowRight size={16}/></button></div></article>)}</div></> : <p>Không tìm thấy câu phù hợp.</p>}</>}
  </section>;
}
