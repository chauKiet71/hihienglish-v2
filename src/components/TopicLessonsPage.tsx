import { useRef, useState } from "react";
import type { CSSProperties, RefObject } from "react";
import type { LucideIcon } from "lucide-react";
import {
  ArrowLeft, ArrowRight, BookOpen, Check, ChevronRight, Crown, Eye, Headphones, Layers, LockKeyhole, Mic,
  PenLine, Play, Sparkle, Star, Target, Users,
} from "lucide-react";
import { canStudySentence } from "../lib/contentAccess";
import type { ContentAccess } from "../lib/contentAccess";
import { levels } from "../data/lessons";
import type { Level, Lesson } from "../data/lessons";
import type { StudyState } from "../lib/storage";
import { LEVEL_COLORS } from "./HomeLevelJourney";
import { Slab3D } from "./Slab3D";
import { useSceneParallax } from "./useSceneParallax";
import "./topic-lessons-3d.css";

type Props = {
  access: ContentAccess | null;
  level: Level;
  topic: { number: number; name: string } | undefined;
  lessons: Lesson[];
  completed: Set<string>;
  study: Pick<StudyState, "lastLesson" | "positions" | "drafts">;
  onBack: () => void;
  onStart: (lesson: Lesson) => void;
};

type RowState = "done" | "now" | "todo" | "locked";
type Filter = "all" | "now" | "todo" | "done";
type Skill = { label: string; icon: LucideIcon; bg: string; fg: string };

/** Skill-practice lessons are titled "<skill> …: <topics>", e.g. "Đọc và chọn thông tin: …". */
const SKILLS: [RegExp, Skill][] = [
  [/^Nghe[^:]*:/i, { label: "Nghe", icon: Headphones, bg: "#e1eefc", fg: "#2f6fbf" }],
  [/^Đọc[^:]*:/i, { label: "Đọc", icon: Eye, bg: "#ebe6fb", fg: "#6a53cf" }],
  [/^Luyện nói[^:]*:/i, { label: "Nói", icon: Mic, bg: "#fde9da", fg: "#c0652c" }],
  [/^Viết[^:]*:/i, { label: "Viết", icon: PenLine, bg: "#fff1c9", fg: "#a87807" }],
  [/^Đóng vai[^:]*:/i, { label: "Đóng vai", icon: Users, bg: "#e2f4ea", fg: "#1f8a62" }],
];
const FILTERS: { id: Filter; label: string }[] = [
  { id: "all", label: "Tất cả" },
  { id: "now", label: "Đang học" },
  { id: "todo", label: "Chưa học" },
  { id: "done", label: "Hoàn thành" },
];
const TOPIC_PARALLAX = { baseX: 12, baseY: -20, rangeX: 16, rangeY: 28 };
const pad = (value: number) => String(value).padStart(2, "0");

export function TopicLessonsPage({ level, topic, lessons, completed, study, access, onBack, onStart }: Props) {
  const heroRef = useRef<HTMLElement>(null);
  const rigRef = useRef<HTMLDivElement>(null);
  const [filter, setFilter] = useState<Filter>("all");
  useSceneParallax(heroRef, rigRef, TOPIC_PARALLAX);

  const colors = LEVEL_COLORS[level];
  const levelName = levels.find(item => item.id === level)?.name ?? "";
  const topicLabel = topic ? `Chủ đề ${pad(topic.number)}` : "Chủ đề";

  const rows = lessons.map((lesson, index) => {
    const done = lesson.sentences.filter(sentence => completed.has(sentence.id)).length;
    const total = lesson.sentences.length;
    const percent = total ? Math.round(done / total * 100) : 0;
    const number = lesson.lessonNumber ?? index + 1;
    const started = done > 0 || study.lastLesson === lesson.id || lesson.id in study.positions || lesson.sentences.some(sentence => study.drafts[sentence.id]?.length);
    const lockedCount = access ? lesson.sentences.filter(sentence => !canStudySentence(access, lesson, sentence)).length : 0;
    const locked = lockedCount === total;
    const status = locked ? "Bài học Pro" : percent === 100 ? "Hoàn thành" : started ? "Tiếp tục học" : "Chưa bắt đầu";
    const state: RowState = locked ? "locked" : percent === 100 ? "done" : started ? "now" : "todo";
    const skill = SKILLS.find(([pattern]) => pattern.test(lesson.title))?.[1];
    return { lesson, done, total, percent, number, status, state, skill };
  });

  // The lesson the main button opens: the last one studied, else the next unfinished one.
  const current = rows.find(row => row.lesson.id === study.lastLesson && row.state !== "locked" && row.state !== "done")
    ?? rows.find(row => row.state === "now")
    ?? rows.find(row => row.state === "todo")
    ?? rows.find(row => row.state !== "locked")
    ?? rows[0];
  const totalSentences = rows.reduce((sum, row) => sum + row.total, 0);
  const doneSentences = rows.reduce((sum, row) => sum + row.done, 0);
  const topicPercent = totalSentences ? Math.round(doneSentences / totalSentences * 100) : 0;
  const counts = {
    done: rows.filter(row => row.state === "done").length,
    now: rows.filter(row => row.state === "now").length,
    todo: rows.filter(row => row.state === "todo").length,
    locked: rows.filter(row => row.state === "locked").length,
  };
  const ctaVerb = current?.state === "now" ? "Học tiếp" : current?.state === "done" ? "Ôn lại" : current?.state === "locked" ? "Mở" : "Bắt đầu";

  const visible = rows.filter(row => filter === "all"
    || (filter === "todo" ? row.state === "todo" || row.state === "locked" : row.state === filter));
  const groups = [
    { id: "main", label: "Bài học chính", pill: "Từ vựng & mẫu câu", rows: visible.filter(row => !row.skill) },
    { id: "skills", label: "Luyện kỹ năng", pill: "Nghe · Đọc · Nói · Viết", rows: visible.filter(row => row.skill) },
  ].filter(group => group.rows.length);
  const showGroupLabels = rows.some(row => row.skill) && rows.some(row => !row.skill);
  const titleWords = (topic?.name ?? "Chủ đề chưa có").split(" ");

  return <div className="topic-lessons-page tl-page page-enter"
    style={{ "--lv": colors.color, "--lv-d": colors.deep } as CSSProperties}>
    <div className="tl-crumbs">
      <button type="button" className="tl-back" onClick={onBack}><ArrowLeft size={17} aria-hidden="true" /> Tất cả chủ đề</button>
      <span aria-hidden="true">{level} · {levelName}</span>
      <span className="tl-sep" aria-hidden="true">/</span>
      <span className="tl-crumb-current" aria-hidden="true">{topicLabel}</span>
    </div>

    <section ref={heroRef} className="tl-hero" aria-labelledby="topic-lessons-title">
      <div className="tl-hero-copy">
        <span className="tl-kicker"><span className="tl-kicker-level">{level}</span>{topicLabel.toUpperCase()}</span>
        <h1 id="topic-lessons-title">
          {titleWords.map((word, index) => <span key={index}>
            <span className="h3d-w" style={{ animationDelay: `${0.1 + index * 0.07}s` }}>{word}</span>
            {index < titleWords.length - 1 ? " " : ""}
          </span>)}
        </h1>
        <p className="tl-desc">{topic ? "Học từng câu, gõ từng từ. Hoàn thành từng bài theo nhịp của bạn." : "Chủ đề này chưa có bài học. Hãy chọn một chủ đề khác."}</p>
        {rows.length > 0 && <>
          <div className="tl-stats">
            <span className="tl-stat"><span className="tl-stat-icon is-green"><Layers size={16} aria-hidden="true" /></span><b>{rows.length}</b> bài học</span>
            <span className="tl-stat"><span className="tl-stat-icon is-lilac"><Target size={16} aria-hidden="true" /></span><b>{totalSentences}</b> câu mẫu</span>
            <span className="tl-stat"><span className="tl-stat-icon is-peach"><Check size={16} aria-hidden="true" /></span><b>{counts.done}</b> bài hoàn thành</span>
          </div>
          <div className="tl-progress">
            <span className="tl-progress-track" aria-hidden="true"><i style={{ width: `${topicPercent}%` }} /></span>
            <span>{doneSentences}/{totalSentences} câu · {topicPercent}%</span>
          </div>
          {current && <button type="button" className="tl-cta" onClick={() => onStart(current.lesson)}>
            <span>{ctaVerb} Bài {pad(current.number)}<small>{current.lesson.title} · {current.done}/{current.total} câu</small></span>
            <span className="tl-cta-arrow"><ArrowRight size={19} aria-hidden="true" /></span>
          </button>}
        </>}
      </div>
      <TopicScene rigRef={rigRef} level={level} topicNumber={topic?.number} percent={topicPercent} deep={colors.deep} />
    </section>

    {rows.length > 0 && <section className="topic-lessons-section tl-lessons" aria-label="Các bài học trong chủ đề">
      <div className="tl-section-head">
        <div>
          <h2>Lộ trình bài học</h2>
          <p>{[
            counts.done && `${counts.done} bài đã xong`,
            counts.now && `${counts.now} bài đang học`,
            counts.todo && `${counts.todo} bài chờ bạn`,
            counts.locked && `${counts.locked} bài Pro`,
          ].filter(Boolean).join(" · ")}</p>
        </div>
        <div className="tl-filters" role="group" aria-label="Lọc bài học">
          {FILTERS.map(item => <button key={item.id} type="button" aria-pressed={filter === item.id}
            className={filter === item.id ? "is-on" : ""} onClick={() => setFilter(item.id)}>{item.label}</button>)}
        </div>
      </div>

      <div className="topic-lessons-list" key={filter}>
        {groups.map(group => <div key={group.id} className="tl-group">
          {showGroupLabels && <div className="tl-group-label">{group.label}<span>{group.pill}</span></div>}
          <div className="tl-path">
            {group.rows.map((row, index) => {
              const isCurrent = row === current && (row.state === "now" || row.state === "todo");
              const preview = row.state === "locked" ? "Mở khóa với gói Pro" : row.lesson.sentences[0]?.vi;
              const SkillIcon = row.skill?.icon;
              return <button type="button" key={row.lesson.id}
                className={`topic-lesson-row tl-row is-${row.state} ${isCurrent ? "is-current" : ""}`}
                style={{ "--d": `${index * 0.035}s` } as CSSProperties}
                onClick={() => onStart(row.lesson)}
                aria-label={`Bài ${row.number}: ${row.lesson.title}, ${row.done}/${row.total} câu hoàn thành. ${row.status}`}>
                <span className="tl-card" aria-hidden="true" />
                <span className="tl-coin" aria-hidden="true">
                  {row.state === "done" ? <Check size={26} strokeWidth={3} /> : row.state === "locked" ? <LockKeyhole size={24} /> : pad(row.number)}
                </span>
                <span className="tl-copy">
                  <span className="tl-over">BÀI {pad(row.number)} · {row.total} CÂU
                    {row.skill && SkillIcon && <span className="tl-skill" style={{ background: row.skill.bg, color: row.skill.fg }}><SkillIcon size={12} aria-hidden="true" />{row.skill.label}</span>}
                  </span>
                  <strong>{row.lesson.title}</strong>
                  {preview && <span className="tl-preview">{row.state === "locked" ? preview : `“${preview}”`}</span>}
                  {(row.state === "now" || row.state === "done") && row.done > 0 && <span className="tl-mini" aria-hidden="true">
                    <span><i style={{ width: `${row.percent}%` }} /></span>{row.done}/{row.total} câu
                  </span>}
                </span>
                <span className="tl-status" aria-hidden="true">
                  {row.state === "locked"
                    ? <span className="topic-lesson-pro tl-pill is-pro"><Crown size={14} fill="currentColor" strokeWidth={1.5} /> Pro</span>
                    : row.state === "done"
                      ? <span className="tl-pill is-done"><Check size={14} strokeWidth={3} /> Hoàn thành</span>
                      : row.state === "now"
                        ? <span className="tl-pill is-now"><Play size={13} fill="currentColor" /> Học tiếp</span>
                        : <span className="tl-pill is-todo"><Play size={13} fill="currentColor" /> Bắt đầu</span>}
                </span>
                <ChevronRight className="tl-chevron" size={22} aria-hidden="true" />
              </button>;
            })}
          </div>
        </div>)}
        {!visible.length && <p className="tl-filter-empty">Không có bài học nào trong mục này.</p>}
      </div>
    </section>}

    {topic && !lessons.length && <div className="topic-lessons-empty"><BookOpen size={24} /><strong>Chưa có bài học</strong><p>Chủ đề này chưa có bài học để bắt đầu.</p><button type="button" onClick={onBack}>Xem các chủ đề</button></div>}
    {!topic && <div className="topic-lessons-empty"><BookOpen size={24} /><strong>Không tìm thấy chủ đề</strong><p>Quay lại danh sách chủ đề để chọn một mục đang có.</p><button type="button" onClick={onBack}>Xem các chủ đề</button></div>}
  </div>;
}

/** Decorative 3D scene shared by every topic: a numbered topic card with real progress, plus floating props. */
function TopicScene({ rigRef, level, topicNumber, percent, deep }: {
  rigRef: RefObject<HTMLDivElement | null>;
  level: Level;
  topicNumber: number | undefined;
  percent: number;
  deep: string;
}) {
  return <div className="tl-scene" aria-hidden="true">
    <div className="h3d-ground" />
    <div className="h3d-rig" ref={rigRef}>
      <div className="h3d-orbit"><div className="h3d-orbit-spin"><span className="h3d-moon" /><span className="h3d-moon is-lilac" /></div></div>
      <div className="h3d-obj h3d-book is-butter" style={{ transform: "translate3d(-270px, 90px, -40px) rotateZ(-4deg)" }}>
        <div className="h3d-bob" style={{ "--dur": "7s", "--amp": "-6px" } as CSSProperties}><Slab3D depth={26} side="#d6a944" /></div>
      </div>
      <div className="h3d-obj h3d-book is-green" style={{ transform: "translate3d(-250px, 50px, -10px) rotateZ(3deg)" }}>
        <div className="h3d-bob" style={{ "--dur": "7s", "--amp": "-6px", "--delay": "-.4s" } as CSSProperties}><Slab3D depth={26} side="#156a4d" /></div>
      </div>
      <div className="h3d-obj tl-topic-card" style={{ transform: "translate3d(-115px, -110px, 0)" }}>
        <div className="h3d-bob" style={{ "--dur": "6.5s", "--amp": "-12px" } as CSSProperties}>
          <Slab3D depth={24} side={deep}>
            <span className="tl-topic-card-level">{level}</span>
            <span className="tl-topic-card-label">CHỦ ĐỀ</span>
            <span className="tl-topic-card-number">{topicNumber ? pad(topicNumber) : "–"}</span>
            <span className="tl-topic-card-bar"><i style={{ width: `${percent}%` }} /></span>
            <span className="tl-topic-card-percent">{percent}% hoàn thành</span>
          </Slab3D>
        </div>
      </div>
      <div className="h3d-obj h3d-key is-a" style={{ transform: "translate3d(-280px, -190px, 70px)" }}>
        <div className="h3d-bob" style={{ "--dur": "5.2s", "--amp": "-16px", "--rz0": "-8deg", "--rz1": "4deg" } as CSSProperties}><Slab3D depth={20} side="#e4b48a">A</Slab3D></div>
      </div>
      <div className="h3d-obj h3d-key is-star" style={{ transform: "translate3d(150px, -200px, 50px)" }}>
        <div className="h3d-bob" style={{ "--dur": "4.6s", "--amp": "-16px", "--rz0": "10deg", "--rz1": "-6deg", "--delay": "-1s" } as CSSProperties}><Slab3D depth={18} side="#d9a73a"><Star size={30} fill="currentColor" strokeWidth={0} /></Slab3D></div>
      </div>
      <div className="h3d-obj h3d-key is-lang" style={{ transform: "translate3d(175px, -40px, 120px)" }}>
        <div className="h3d-bob" style={{ "--dur": "5.8s", "--amp": "-14px", "--rz0": "6deg", "--rz1": "-8deg", "--delay": "-2s" } as CSSProperties}><Slab3D depth={18} side="#b5a6ec">Aa</Slab3D></div>
      </div>
      <div className="h3d-obj h3d-key is-hi" style={{ transform: "translate3d(110px, 100px, 150px)" }}>
        <div className="h3d-bob" style={{ "--dur": "6.2s", "--amp": "-18px", "--rz0": "-6deg", "--rz1": "8deg", "--delay": "-3s" } as CSSProperties}><Slab3D depth={22} side="#1a6a4e">Hi</Slab3D></div>
      </div>
      <div className="h3d-obj h3d-check" style={{ transform: "translate3d(-150px, 140px, 140px)" }}>
        <div className="h3d-bob" style={{ "--dur": "4.2s", "--amp": "-10px", "--delay": "-.8s" } as CSSProperties}><Slab3D depth={10} side="#146a4d"><Check size={26} strokeWidth={3} /></Slab3D></div>
      </div>
      <span className="h3d-spark" style={{ left: -320, top: -40, width: 20, height: 20 }}><Sparkle fill="currentColor" strokeWidth={0} /></span>
      <span className="h3d-spark is-lilac" style={{ left: 60, top: -250, width: 15, height: 15, animationDelay: "-1s" }}><Sparkle fill="currentColor" strokeWidth={0} /></span>
      <span className="h3d-spark" style={{ left: 230, top: 120, width: 24, height: 24, animationDelay: "-1.8s" }}><Sparkle fill="currentColor" strokeWidth={0} /></span>
    </div>
  </div>;
}
