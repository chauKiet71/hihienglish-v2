import { ArrowLeft, BookOpen, Check, ChevronRight, Crown, LockKeyhole, Play, Sparkles, Sprout } from "lucide-react";
import { canStudySentence } from "../lib/contentAccess";
import type { ContentAccess } from "../lib/contentAccess";
import type { Level, Lesson } from "../data/lessons";
import type { StudyState } from "../lib/storage";
import "./topic-lessons-page.css";

export function TopicLessonsPage({ level, topic, lessons, completed, study, access, onBack, onStart }: {
  access: ContentAccess | null;
  level: Level;
  topic: { number: number; name: string } | undefined;
  lessons: Lesson[];
  completed: Set<string>;
  study: Pick<StudyState, "lastLesson" | "positions" | "drafts">;
  onBack: () => void;
  onStart: (lesson: Lesson) => void;
}) {
  const topicLabel = topic ? `Chủ đề ${String(topic.number).padStart(2, "0")}` : "Chủ đề";
  return <div className="topic-lessons-page page-enter">
    <button type="button" className="topic-lessons-back" onClick={onBack}><ArrowLeft size={17} /> Tất cả chủ đề</button>
    <section className="topic-lessons-hero" aria-labelledby="topic-lessons-title">
      <div className="topic-lessons-hero-copy">
        <span className="topic-lessons-kicker"><Sparkles size={15} /> {level} · {topicLabel}</span>
        <h1 id="topic-lessons-title">{topic?.name ?? "Chủ đề chưa có"}</h1>
        <p>{topic ? "Khám phá từng bài học và tiến bộ theo nhịp của bạn." : "Chủ đề này chưa có bài học. Hãy chọn một chủ đề khác."}</p>
      </div>
      <div className="topic-lessons-art" aria-hidden="true">
        <span className="topic-art-orbit" />
        <span className="topic-art-book topic-art-book-back"><BookOpen size={44} strokeWidth={1.8} /></span>
        <span className="topic-art-book topic-art-book-front"><BookOpen size={48} strokeWidth={1.8} /></span>
        <span className="topic-art-leaf"><Sprout size={43} strokeWidth={1.8} /></span>
        <Sparkles className="topic-art-sparkle" size={24} />
      </div>
    </section>

    <section className="topic-lessons-section" aria-label="Các bài học trong chủ đề">
      <div className="topic-lessons-list">
        {lessons.map((lesson, index) => {
          const done = lesson.sentences.filter(sentence => completed.has(sentence.id)).length;
          const total = lesson.sentences.length;
          const percent = total ? Math.round(done / total * 100) : 0;
          const number = lesson.lessonNumber ?? index + 1;
          const started = done > 0 || study.lastLesson === lesson.id || lesson.id in study.positions || lesson.sentences.some(sentence => study.drafts[sentence.id]?.length);
          const lockedCount = access ? lesson.sentences.filter(sentence => !canStudySentence(access, lesson, sentence)).length : 0;
          const locked = lockedCount === total;
          const status = locked ? "Bài học Pro" : percent === 100 ? "Hoàn thành" : started ? "Tiếp tục học" : "Chưa bắt đầu";
          return <button type="button" className="topic-lesson-row" key={lesson.id} onClick={() => onStart(lesson)} aria-label={`Bài ${number}: ${lesson.title}, ${done}/${total} câu hoàn thành. ${status}`}>
            <span className="topic-lesson-number" aria-hidden="true">{locked ? <LockKeyhole size={24}/> : String(number).padStart(2, "0")}</span>
            <span className="topic-lesson-copy"><span className="topic-lesson-overline">BÀI {String(number).padStart(2, "0")} · {total} CÂU</span><strong>{lesson.title}</strong><span>{lesson.grammar || lesson.subtitle}</span></span>
            <span className="topic-lesson-result" aria-hidden="true">{locked ? <span className="topic-lesson-pro"><Crown size={14} fill="currentColor" strokeWidth={1.5}/> Pro</span> : done ? <span className="topic-lesson-ring" style={{ background: `conic-gradient(#26956a ${percent}%, #dcebdd 0)` }}><span>{percent}%</span></span> : <span className="topic-lesson-start"><Play size={13} fill="currentColor" /> {status}</span>}{!locked && percent === 100 && <Check className="topic-lesson-check" size={17} />}</span>
            <ChevronRight className="topic-lesson-chevron" size={24} aria-hidden="true" />
          </button>;
        })}
      </div>
      {topic && !lessons.length && <div className="topic-lessons-empty"><BookOpen size={24} /><strong>Chưa có bài học</strong><p>Chủ đề này chưa có bài học để bắt đầu.</p><button type="button" onClick={onBack}>Xem các chủ đề</button></div>}
      {!topic && <div className="topic-lessons-empty"><BookOpen size={24} /><strong>Không tìm thấy chủ đề</strong><p>Quay lại danh sách chủ đề để chọn một mục đang có.</p><button type="button" onClick={onBack}>Xem các chủ đề</button></div>}
    </section>
  </div>;
}
