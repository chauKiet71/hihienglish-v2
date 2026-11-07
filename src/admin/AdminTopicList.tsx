import { topicAccessId } from "../lib/contentAccess";
import { ChevronDown, ChevronRight, FolderOpen } from "lucide-react";
import type { TopicGroup } from "./groupLessons";
import "./admin-topics.css";

type Props = {
  groups: TopicGroup[];
  query: string;
  access: Record<string, "free" | "pro">;
  expanded: string | null;
  setExpanded: (id: string | null) => void;
  setAccess: (id: string, value: "free" | "pro" | "inherit") => Promise<void>;
};
export function AdminTopicList({ groups, query, access, expanded, setExpanded, setAccess }: Props) {
  const source = { access };
  return <div className="admin-topic-list">{groups.map((group, index) => <details className="admin-topic-group" key={group.key} open={query.trim() || index === 0 ? true : undefined}>
    <summary><span className="admin-topic-folder"><FolderOpen size={21}/></span><span className="admin-topic-heading"><span>{group.level} · CHỦ ĐỀ {String(group.number).padStart(2, "0")}</span><strong>{group.name}</strong></span><span className="admin-topic-count">{group.lessons.length} bài học{access[topicAccessId(group.level, group.number)] === "pro" ? " · Pro" : ""}</span><ChevronDown className="admin-topic-chevron" size={19}/></summary>
    <div className="admin-topic-access"><label>Quyền truy cập chủ đề<select aria-label={`Quyền truy cập chủ đề ${group.level} ${group.name}`} value={access[topicAccessId(group.level, group.number)] ?? "free"} onChange={event => setAccess(topicAccessId(group.level, group.number), event.target.value as "free" | "pro")}><option value="free">Theo từng bài / câu</option><option value="pro">Khóa toàn bộ chủ đề · Pro</option></select></label><p>Khóa Pro áp dụng cho tất cả bài và câu trong chủ đề. Khi bỏ khóa chủ đề, quyền riêng của từng bài và câu được giữ lại.</p></div>
    <div className="admin-topic-lessons">{group.lessons.map(item => <div className="admin-lesson" key={item.id}><div className="admin-lesson-row"><button className="admin-lesson-open" type="button" aria-expanded={expanded === item.id} onClick={() => setExpanded(expanded === item.id ? null : item.id)}>{expanded === item.id ? <ChevronDown size={19}/> : <ChevronRight size={19}/>}<span className="admin-level">{item.level}</span><span><strong>{item.title}</strong><small>{item.sentences.length} câu · {item.subtitle}</small></span></button><select aria-label={`Quyền truy cập bài ${item.title}`} disabled={access[topicAccessId(group.level, group.number)] === "pro"} value={access[topicAccessId(group.level, group.number)] === "pro" ? "pro" : source.access[item.id] || "free"} onChange={event => setAccess(item.id, event.target.value as "free" | "pro")}><option value="free">Miễn phí</option><option value="pro">Pro</option></select></div>{expanded === item.id && <div className="admin-sentences">{item.sentences.map((sentence, index) => <div className="admin-sentence" key={sentence.id}><span className="admin-sentence-number">{String(index + 1).padStart(2, "0")}</span><div><strong>{sentence.vi}</strong><small>{sentence.en}</small></div><select aria-label={`Quyền truy cập câu ${index + 1} trong ${item.title}`} disabled={access[topicAccessId(group.level, group.number)] === "pro"} value={access[topicAccessId(group.level, group.number)] === "pro" ? "pro" : source.access[sentence.id] || "inherit"} onChange={event => setAccess(sentence.id, event.target.value as "free" | "pro" | "inherit")}><option value="inherit">Theo bài</option><option value="free">Miễn phí</option><option value="pro">Pro</option></select></div>)}</div>}</div>)}</div>
  </details>)}</div>;
}
