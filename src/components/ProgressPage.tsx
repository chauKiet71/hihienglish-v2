import { BookOpen, Check, ChevronRight, Flame } from "lucide-react";
import type { Level } from "../data/lessons";
import "./progress-page.css";

type LevelProgress = {
  id: Level;
  name: string;
  completed: number;
  total: number;
};

type Props = {
  completedSentences: number;
  completedLessons: number;
  streak: number;
  totalSentences: number;
  levels: LevelProgress[];
  onSelectLevel: (level: Level) => void;
};

export function ProgressPage({ completedSentences, completedLessons, streak, totalSentences, levels, onSelectLevel }: Props) {
  const statistics = [
    { icon: <Check size={27} strokeWidth={3} />, value: completedSentences, label: "Câu đã viết đúng", tone: "mint" },
    { icon: <BookOpen size={26} strokeWidth={2.3} />, value: completedLessons, label: "Bài đã hoàn thành", tone: "sage" },
    { icon: <Flame size={26} fill="currentColor" strokeWidth={1.7} />, value: streak, label: "Ngày học liên tiếp", tone: "amber" },
  ];

  return (
    <div className="progress-page page-enter">
      <header className="progress-hero">
        <div className="progress-hero-copy">
          <div className="progress-eyebrow">NHÌN LẠI ĐỂ TIẾN XA HƠN</div>
          <h1>Mỗi bước đều <span>đáng kể.</span></h1>
          <p>Tiến bộ của bạn bắt đầu từ những điều nhỏ nhất.</p>
        </div>
        <svg className="progress-landscape" viewBox="0 0 510 164" preserveAspectRatio="xMidYMax meet" aria-hidden="true">
          <defs>
            <linearGradient id="progress-hill-back" x1="0" y1="0" x2="0" y2="1"><stop stopColor="#d6efdc"/><stop offset="1" stopColor="#eff8ed"/></linearGradient>
            <linearGradient id="progress-hill-front" x1="0" y1="0" x2="0" y2="1"><stop stopColor="#b8dfb6"/><stop offset="1" stopColor="#eaf6e8"/></linearGradient>
          </defs>
          <path d="M0 164 Q70 150 105 121 Q151 79 189 116 Q218 139 254 113 Q315 68 350 92 Q381 111 402 91 Q428 67 449 90 Q480 119 510 134 L510 164Z" fill="url(#progress-hill-back)"/>
          <path d="M135 164 L348 17 L510 148 L510 164Z" fill="url(#progress-hill-front)"/>
          <path d="M287 60 L348 17 L397 60 Q369 52 348 52 Q324 52 287 60Z" fill="#d7efd1" opacity=".85"/>
          <path d="M347 17 V-5" stroke="#578c60" strokeWidth="3" strokeLinecap="round"/>
          <path d="M348 -4 Q363 -9 376 -2 Q364 6 348 4Z" fill="#80c866"/>
          <path d="M401 91 Q429 65 448 88" fill="none" stroke="#d7edd4" strokeWidth="15" strokeLinecap="round" opacity=".65"/>
        </svg>
      </header>

      <div className="progress-stats" aria-label="Thành quả học tập">
        {statistics.map((stat) => (
          <div className="stat-card progress-stat-card" key={stat.label}>
            <span className={`progress-stat-icon ${stat.tone}`} aria-hidden="true">{stat.icon}</span>
            <span className="progress-stat-copy"><strong>{stat.value}</strong><span>{stat.label}</span></span>
          </div>
        ))}
      </div>

      <section className="progress-journey" aria-labelledby="progress-journey-title">
        <div className="progress-journey-heading">
          <h2 id="progress-journey-title">Hành trình A1 → C2</h2>
          <p>Bạn đã chinh phục {completedSentences}/{totalSentences} câu.</p>
        </div>
        <div className="progress-level-list">
          {levels.map((item) => {
            const percent = item.total ? Math.min(100, (item.completed / item.total) * 100) : 0;
            return (
              <button className="progress-level-row" type="button" key={item.id}
                onClick={() => onSelectLevel(item.id)}
                aria-label={`Xem cấp độ ${item.id} ${item.name}, đã hoàn thành ${item.completed} trên ${item.total} câu`}>
                <span className="progress-code" aria-hidden="true">{item.id}</span>
                <span className="progress-level-main">
                  <strong>{item.name}</strong>
                  <span className="progress-bar" aria-hidden="true"><span style={{ width: `${percent}%` }} /></span>
                </span>
                <span className="progress-count">{item.completed}/{item.total} câu</span>
                <ChevronRight className="progress-arrow" size={19} aria-hidden="true" />
              </button>
            );
          })}
        </div>
      </section>
    </div>
  );
}
