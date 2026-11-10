import { CircleHelp, Volume2, VolumeX, X } from "lucide-react";
import type { Lesson, Sentence } from "../data/lessons";

interface StudyHeaderProps {
  lesson: Lesson;
  sentences: Sentence[];
  currentIndex: number;
  completed: Set<string>;
  review: boolean;
  exitLabel: string;
  summary: boolean;
  sound: boolean;
  onExit: () => void;
  onSelect: (index: number) => void;
  onToggleSound: () => void;
  onHelp: () => void;
}

export function StudyHeader({
  lesson,
  sentences,
  currentIndex,
  completed,
  review,
  exitLabel,
  summary,
  sound,
  onExit,
  onSelect,
  onToggleSound,
  onHelp,
}: StudyHeaderProps) {
  return (
    <>
      <header className="study-topbar">
        <button
          className="study-exit icon-button"
          aria-label={exitLabel}
          title={exitLabel}
          onClick={onExit}
        >
          <X size={20} />
        </button>
        <div className="sentence-progress">
          <div
            className="sentence-progress-track"
            role="progressbar"
            aria-label="Tiến trình câu hỏi"
            aria-valuemin={0}
            aria-valuemax={sentences.length}
            aria-valuenow={currentIndex + 1}
            aria-valuetext={`Câu ${currentIndex + 1} trên ${sentences.length}`}
          >
            <span
              className="sentence-progress-fill"
              style={{
                width: `${((currentIndex + 1) / sentences.length) * 100}%`,
              }}
            />
          </div>
          <span
            className="sentence-progress-runner"
            aria-hidden="true"
            style={{ left: `${((currentIndex + 1) / sentences.length) * 100}%` }}
          >
            {currentIndex + 1}
          </span>
          <div
            className="sentence-steps"
            role="group"
            aria-label="Danh sách câu"
          >
            {sentences.map((sentence, index) => (
              <button
                key={sentence.id}
                title={`Câu ${index + 1}`}
                aria-label={`Câu ${index + 1}${completed.has(sentence.id) ? ", đã hoàn thành" : ""}`}
                aria-current={currentIndex === index ? "step" : undefined}
                onClick={() => onSelect(index)}
              />
            ))}
          </div>
        </div>
        <div className="study-topbar-actions">
          <button
            className="icon-button"
            aria-label={
              sound ? "Tắt âm thanh chúc mừng" : "Bật âm thanh chúc mừng"
            }
            title={sound ? "Tắt âm thanh chúc mừng" : "Bật âm thanh chúc mừng"}
            aria-pressed={sound}
            onClick={onToggleSound}
          >
            {sound ? <Volume2 size={19} /> : <VolumeX size={19} />}
          </button>
          <button
            className="study-help-button icon-button"
            aria-label="Hướng dẫn học"
            title="Hướng dẫn học"
            onClick={onHelp}
          >
            <CircleHelp size={19} />
          </button>
        </div>
      </header>
      {!summary && (
        <div className="study-lesson-heading">
          <div>
            <div className="eyebrow">
              {review
                ? "ÔN TẬP CÂU ĐÃ LƯU"
                : `${lesson.level} · ${lesson.grammar || lesson.subtitle}`}
            </div>
            <h1>{review ? "Ôn một chút, nhớ lâu hơn." : lesson.title}</h1>
          </div>
          <span className="study-question-count">
            <strong key={currentIndex}>{String(currentIndex + 1).padStart(2, "0")}</strong>
            <span>/ {sentences.length} câu</span>
          </span>
        </div>
      )}
    </>
  );
}
