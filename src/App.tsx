import { topicAccessId } from "./lib/contentAccess";
import { useEffect, useRef } from "react";
import type { CSSProperties } from "react";
import {
  ArrowRight,
  AudioLines,
  BarChart3,
  BookOpen,
  Bookmark,
  Check,
  CheckCheck,
  ChevronDown,
  ChevronLeft,
  Crown,
  Flame,
  Lightbulb,
  Star,
  Trophy,
  UserRound,
  Turtle,
  Volume2,
  VolumeX,
  X,
} from "lucide-react";
import { lessons, levels } from "./data/lessons";
import type { Sentence } from "./data/lessons";
import type { Lesson } from "./data/lessons";
import { HomeHero3D } from "./components/HomeHero3D";
import type { HeroResume } from "./components/HomeHero3D";
import { HomeLevelJourney } from "./components/HomeLevelJourney";
import { HomeTopicGrid } from "./components/HomeTopicGrid";
import "./components/home-3d.css";
import "./components/practice-3d.css";
import { CelebrationConfetti } from "./components/CelebrationConfetti";
import { StudyHeader } from "./components/StudyHeader";
import { AuthDialog } from "./components/AuthDialog";
import { ProgressImportDialog } from "./components/ProgressImportDialog";
import { ProRequiredDialog } from "./components/ProRequiredDialog";
import { UpgradePage } from "./components/UpgradePage";
import { SidebarProCard } from "./components/SidebarProCard";

// Tạm ẩn thẻ "Nâng cấp Pro" ở sidebar và nút "Pro" ở thanh điều hướng mobile. Đổi thành true để hiện lại.
const SHOW_PRO_ENTRY = false;
import { ProfilePage } from "./components/ProfilePage";
import { FavoritesPage } from "./components/FavoritesPage";
import { TopicLessonsPage } from "./components/TopicLessonsPage";
import { ProgressPage } from "./components/ProgressPage";
import { LeaderboardPage } from "./components/LeaderboardPage";
import { LessonSummary3D } from "./components/LessonSummary3D";
import type { SentenceDraft } from "./lib/practice";
import { useStudyViewModel } from "./useStudyViewModel";
import { useSavedViewModel } from "./useSavedViewModel";
import { usePracticeViewModel } from "./usePracticeViewModel";
import { useProStatusViewModel } from "./useProStatusViewModel";

/** Summary card shown under the hero CTA: the lesson to resume, or the first lesson for new learners. */
function heroResume(lastLesson: Lesson | undefined, completed: Set<string>): HeroResume {
  const lesson = lastLesson ?? lessons[0];
  const done = lesson.sentences.filter(sentence => completed.has(sentence.id)).length;
  const total = lesson.sentences.length;
  return {
    label: `${lastLesson ? "Đang học" : "Bắt đầu"} · ${lesson.level} · Chủ đề ${String(lesson.topicNumber ?? 1).padStart(2, "0")}`,
    title: lesson.lessonNumber ? `Bài ${lesson.lessonNumber} · ${lesson.title}` : lesson.title,
    detail: `${done}/${total} câu đã hoàn thành`,
    percent: total ? Math.round(done / total * 100) : 0,
  };
}

function App() {
  const { study, setStudy, authUser, displayUser, setAuthUser, authChecked, authOpen, setAuthOpen, pendingImport,
    storageError, page, level, setLevel, setTopicNumber, topics, currentTopic,
    isMobile, helpOpen,
    setHelpOpen, toast, setToast, session, sentenceIndex,
    summary, mainRef,
    helpReturnFocusRef, acceptAccount, completedSet, streak, completedLessons, levelProgress,
    lastLesson, openHelp, navigate, openTopic, openProfile, startLesson, startReview, exitPractice,
    toggleSaved, completeSentence, moveSentence, selectSentence, nextSentence, autoPlaySentence,
    toggleSound, saveDraft, logout, chooseImport,
    filteredLessons, savedSentences, contentAccess, proRequired, setProRequired
  } = useStudyViewModel();
  const savedModel = useSavedViewModel(study.saved, setStudy, contentAccess.snapshot);
  const proStatus = useProStatusViewModel(authUser, authChecked, displayUser?.id);
  return (
    <div className={`app-shell ${page === "practice" ? "is-practice" : ""}`}>
      <a className="skip-link" href="#main-content">
        Đến nội dung chính
      </a>
      {page !== "practice" && !isMobile && (
        <aside
          className="sidebar"
          aria-label="Điều hướng chính"
          inert={helpOpen}
        >
          <button
            className="brand"
            aria-label="Hihi English — trang bài học"
            onClick={() => navigate("lessons")}
          >
            <span className="brand-mark" aria-hidden="true">
              <img src="/hihi-logo.png" alt="" width={43} height={44} />
            </span>
            <span aria-hidden="true">
              hihi<span className="brand-english">english</span>
              <span className="brand-dot">.</span>
            </span>
          </button>
          <nav className="main-nav">
            <button
              className={page === "lessons" || page === "topicLessons" ? "active" : ""}
              aria-current={page === "lessons" || page === "topicLessons" ? "page" : undefined}
              onClick={() => navigate("lessons")}
            >
              <BookOpen size={20} />
              Trang chủ
              <span className="nav-active-dot" />
            </button>
            <button
              className={page === "saved" ? "active" : ""}
              aria-current={page === "saved" ? "page" : undefined}
              onClick={() => navigate("saved")}
            >
              <Bookmark size={20} />
              Yêu thích<span className="nav-count">{study.saved.length + (study.customSentences?.length ?? 0)}</span>
            </button>
            <button
              className={page === "progress" ? "active" : ""}
              aria-current={page === "progress" ? "page" : undefined}
              onClick={() => navigate("progress")}
            >
              <BarChart3 size={20} />
              Tiến độ của tôi
            </button>
            <button
              className={page === "leaderboard" ? "active" : ""}
              aria-current={page === "leaderboard" ? "page" : undefined}
              onClick={() => navigate("leaderboard")}
            >
              <Trophy size={20} />
              Bảng xếp hạng
            </button>
            <button className={page === "profile" ? "active" : ""} aria-current={page === "profile" ? "page" : undefined} disabled={!authChecked} onClick={openProfile}><UserRound size={20}/> Cá nhân</button>
          </nav>
          {SHOW_PRO_ENTRY && (
            <SidebarProCard status={proStatus.status} subscription={proStatus.subscription}
              onUpgrade={() => navigate("upgrade")} onRetry={proStatus.refresh} />
          )}
        </aside>
      )}

      <div
        className={`app-body ${page === "practice" ? "study-body" : ""}`}
        inert={helpOpen}
      >
        {page !== "practice" && (
          <header className="topbar">
            <div className="topbar-context">
              <button
                type="button"
                className="brand mobile-header-brand"
                aria-label="Hihi English — trang bài học"
                onClick={() => navigate("lessons")}
              >
                <span className="brand-mark" aria-hidden="true">
                  <img src="/hihi-logo.png" alt="" width={34} height={35} />
                </span>
                <span aria-hidden="true">
                  hihi<span className="brand-english">english</span>
                  <span className="brand-dot">.</span>
                </span>
              </button>
            </div>
            <div className="topbar-actions">
              <span className="streak-pill" title="Số ngày học liên tiếp">
                <Flame size={17} />
                {streak}
                <span>ngày liên tiếp</span>
              </span>
              <span className="topbar-separator" />
              <button
                className="icon-button"
                aria-label={
                  study.sound
                    ? "Tắt âm thanh chúc mừng"
                    : "Bật âm thanh chúc mừng"
                }
                title={
                  study.sound
                    ? "Tắt âm thanh chúc mừng"
                    : "Bật âm thanh chúc mừng"
                }
                aria-pressed={study.sound}
                onClick={toggleSound}
              >
                {study.sound ? <Volume2 size={20} /> : <VolumeX size={20} />}
              </button>
              {displayUser ? (
                <button className="avatar" title="Cá nhân" aria-label="Mở trang Cá nhân" onClick={() => navigate("profile")}>
                  {displayUser.avatarUrl ? <img src={displayUser.avatarUrl} alt="" /> : displayUser.name.charAt(0).toUpperCase()}
                  <span />
                </button>
              ) : (
                <button className="header-login-button" type="button" onClick={() => setAuthOpen(true)}>
                  Đăng nhập
                </button>
              )}
            </div>
          </header>
        )}
        {storageError && (
          <div className="storage-warning" role="alert">
            Trình duyệt chưa lưu được dữ liệu. Bạn vẫn có thể học; hãy cho phép
            lưu trữ trang web rồi tải lại để lưu tiến độ.
          </div>
        )}
        <main
          id="main-content"
          ref={mainRef}
          className={page === "practice" ? "focus-main" : "main-content"}
        >
          {page === "profile" && <ProfilePage user={authUser} study={study} lastLesson={lastLesson} completedLessons={completedLessons} streak={streak} savedSentences={savedSentences} onAvatarSaved={url => setAuthUser(previous => previous && previous.id === authUser?.id ? { ...previous, avatarUrl: url } : previous)} onLogin={() => setAuthOpen(true)} onContinue={startLesson} onProgress={() => navigate("progress")} onSaved={() => navigate("saved")} onReview={() => startReview(savedSentences)} onToggleSound={toggleSound} onLogout={logout}/>} 
          {page === "upgrade" && <UpgradePage user={authUser} subscription={proStatus.subscription}
            subscriptionError={proStatus.status === "error"} onPaid={proStatus.refresh}
            onBrowseLessons={() => navigate("lessons")} onLogin={() => setAuthOpen(true)} />}
          {page === "lessons" && (
            <div className="page-enter">
              <HomeHero3D
                ctaLabel={lastLesson ? "Tiếp tục hành trình" : "Bắt đầu hành trình"}
                onStart={() => startLesson(lastLesson ?? lessons[0])}
                resume={heroResume(lastLesson, completedSet)}
              />
              <section
                className="curriculum"
                aria-labelledby="curriculum-title"
              >
                <div className="section-heading">
                  <div>
                    <h2 id="curriculum-title">Lộ trình của bạn</h2>
                    <p>Sáu cấp độ từ người mới bắt đầu đến thành thạo. Chọn một cấp để xem chủ đề.</p>
                  </div>
                  <span className="cefr-label">
                    <span />
                    Lộ trình A1 → C2
                  </span>
                </div>
                <HomeLevelJourney
                  levels={levels.map(item => {
                    const progress = levelProgress.find(entry => entry.id === item.id);
                    return {
                      id: item.id,
                      name: item.name,
                      percent: progress && progress.total ? Math.round(progress.completed / progress.total * 100) : 0,
                      lessonCount: lessons.filter(entry => entry.level === item.id).length,
                    };
                  })}
                  selected={level}
                  learnerLevel={lastLesson?.level ?? "A1"}
                  onSelect={(next) => {
                    setLevel(next);
                    setTopicNumber(null);
                  }}
                />
                <div
                  id="level-lessons"
                  role="tabpanel"
                  aria-labelledby={`tab-${level}`}
                >
                  <div className="topic-section">
                    <h3>Chủ đề cấp độ {level}</h3>
                    <HomeTopicGrid
                      key={level}
                      level={level}
                      topics={topics.map(topic => {
                        const topicLessons = lessons.filter(entry => entry.level === level && (entry.topicNumber ?? 1) === topic.number);
                        const sentences = topicLessons.flatMap(entry => entry.sentences);
                        const done = sentences.filter(sentence => completedSet.has(sentence.id)).length;
                        return {
                          number: topic.number,
                          name: topic.name,
                          lessonCount: topicLessons.length,
                          percent: sentences.length ? Math.round(done / sentences.length * 100) : 0,
                          locked: !contentAccess.snapshot?.hasPro && contentAccess.snapshot?.access[topicAccessId(level, topic.number)] === "pro",
                        };
                      })}
                      currentTopic={lastLesson?.level === level ? lastLesson.topicNumber ?? 1 : null}
                      onOpen={openTopic}
                    />
                  </div>
                </div>
              </section>
            </div>
          )}

          {page === "topicLessons" && <TopicLessonsPage level={level} topic={currentTopic} lessons={filteredLessons}
            completed={completedSet} study={study} access={contentAccess.snapshot}
            onBack={() => navigate("lessons")} onStart={startLesson} />}

          {page === "saved" && <FavoritesPage key={authUser?.id ?? "guest"} study={study} setStudy={setStudy} model={savedModel} onReview={startReview} onBrowseLessons={() => navigate("lessons")} onNotify={setToast} />}

          {page === "progress" && (() => {
            // The level being worked on: the last lesson's level, else the first level with progress, else A1.
            const progressLevel = lastLesson?.level
              ?? levelProgress.find(item => item.completed > 0 && item.completed < item.total)?.id
              ?? "A1";
            const continueLesson = lastLesson?.level === progressLevel
              ? lastLesson
              : lessons.find(item => item.level === progressLevel && !item.sentences.every(sentence => completedSet.has(sentence.id)))
                ?? lessons.find(item => item.level === progressLevel)
                ?? lessons[0];
            return <ProgressPage
              completedSentences={study.completed.length}
              completedLessons={completedLessons}
              totalLessons={lessons.length}
              streak={streak}
              days={study.days}
              levels={levelProgress}
              currentLevel={progressLevel}
              hasStarted={Boolean(lastLesson) || study.completed.length > 0}
              onSelectLevel={(selectedLevel) => { setLevel(selectedLevel); navigate("lessons"); }}
              onContinue={() => startLesson(continueLesson)}
            />;
          })()}
          {page === "leaderboard" && <LeaderboardPage user={authUser ? { name: displayUser?.name ?? authUser.name, avatarUrl: displayUser?.avatarUrl } : null}
            completedSentences={study.completed.length} completedLessons={completedLessons} streak={streak}
            level={lastLesson?.level ?? "A1"} onLogin={() => setAuthOpen(true)} onStart={() => startLesson(lastLesson ?? lessons[0])} />}
          {page === "practice" && session && (() => {
            // The lesson after this one in curriculum order; none for saved-sentence reviews or the very last lesson.
            const lessonIndex = lessons.findIndex((item) => item.id === session.lesson.id);
            const nextLesson = session.review || lessonIndex < 0 ? undefined : lessons[lessonIndex + 1];
            return (
            <div className="focus-scene page-enter">
              <StudyHeader
                lesson={session.lesson}
                sentences={session.sentences}
                currentIndex={sentenceIndex}
                completed={completedSet}
                review={session.review}
                exitLabel={session.review ? "Về trang Đã lưu" : session.returnToTopic ? "Về danh sách bài học" : "Tất cả bài học"}
                summary={summary}
                sound={study.sound}
                onExit={exitPractice}
                onSelect={selectSentence}
                onToggleSound={toggleSound}
                onHelp={openHelp}
              />
              {summary ? (
                <LessonSummary3D
                  sentenceIds={session.sentences.map((sentence) => sentence.id)}
                  completed={completedSet}
                  lessonTitle={session.lesson.title}
                  review={session.review}
                  sound={study.sound}
                  onRetry={selectSentence}
                  onRestart={() => selectSentence(0)}
                  nextLabel={nextLesson ? "Bài tiếp theo" : "Khám phá tiếp"}
                  nextTitle={nextLesson?.title}
                  onExplore={() => nextLesson ? startLesson(nextLesson, 0) : navigate(session.review ? "saved" : "lessons")}
                />
              ) : (
                <>
                  <Practice
                    key={session.sentences[sentenceIndex].id}
                    autoPlay={autoPlaySentence}
                    sentence={session.sentences[sentenceIndex]}
                    index={sentenceIndex}
                    total={session.sentences.length}
                    mobile={isMobile}
                    draft={
                      study.drafts[session.sentences[sentenceIndex].id] ?? ""
                    }
                    sound={study.sound}
                    saved={session.sentences[sentenceIndex].id.startsWith("custom-") || study.saved.includes(session.sentences[sentenceIndex].id)}
                    onSave={() =>
                      session.sentences[sentenceIndex].id.startsWith("custom-") ? setToast("Câu này đã có trong Câu của tôi.") : toggleSaved(session.sentences[sentenceIndex].id)
                    }
                    onDraft={saveDraft}
                    onComplete={() =>
                      completeSentence(session.sentences[sentenceIndex].id)
                    }
                    onPrevious={() => moveSentence(sentenceIndex - 1)}
                    onNext={nextSentence}
                    notify={setToast}
                  />
                </>
              )}
            </div>
            );
          })()}
        </main>
        {page !== "practice" && isMobile && (
          <nav className="mobile-bottom-nav" aria-label="Điều hướng mobile">
            <button type="button" aria-current={page === "lessons" || page === "topicLessons" ? "page" : undefined} onClick={() => navigate("lessons")}>
              <BookOpen size={21} aria-hidden="true" /><span>Trang chủ</span>
            </button>
            <button type="button" aria-current={page === "saved" ? "page" : undefined} onClick={() => navigate("saved")}>
              <Bookmark size={21} aria-hidden="true" /><span>Yêu thích</span>
            </button>
            <button type="button" aria-current={page === "progress" ? "page" : undefined} onClick={() => navigate("progress")}>
              <BarChart3 size={21} aria-hidden="true" /><span>Tiến độ</span>
            </button>
            <button type="button" aria-current={page === "leaderboard" ? "page" : undefined} onClick={() => navigate("leaderboard")}>
              <Trophy size={21} aria-hidden="true" /><span>Xếp hạng</span>
            </button>
            {SHOW_PRO_ENTRY && (
              <button type="button" aria-current={page === "upgrade" ? "page" : undefined} onClick={() => navigate("upgrade")}>
                <Crown size={21} aria-hidden="true" /><span>Pro</span>
              </button>
            )}
            <button type="button" aria-current={page === "profile" ? "page" : undefined} disabled={!authChecked} onClick={openProfile}>
              <UserRound size={21} aria-hidden="true" /><span>Cá nhân</span>
            </button>
          </nav>
        )}
      </div>
      {toast && (
        <div className="toast" role="status">
          <Check size={18} />
          {toast}
          <button aria-label="Đóng thông báo" onClick={() => setToast("")}>
            <X size={15} />
          </button>
        </div>
      )}
      {helpOpen && (
        <HelpDialog
          onClose={() => setHelpOpen(false)}
          returnFocusTo={helpReturnFocusRef.current}
        />
      )}
      {authOpen && <AuthDialog user={authUser} onClose={() => setAuthOpen(false)} onAuthenticated={acceptAccount} onLogout={logout}/>}
      {proRequired !== null && <ProRequiredDialog onClose={() => setProRequired(null)} onUpgrade={() => { setProRequired(null); navigate("upgrade"); }} />}
      {pendingImport && <ProgressImportDialog onChoose={chooseImport}/>}
    </div>
  );
}

function Practice({
  autoPlay,
  sentence,
  index,
  total,
  mobile,
  draft,
  sound,
  saved,
  onSave,
  onDraft,
  onComplete,
  onPrevious,
  onNext,
  notify,
}: {
  autoPlay: boolean;
  sentence: Sentence;
  index: number;
  total: number;
  mobile: boolean;
  draft: SentenceDraft;
  sound: boolean;
  saved: boolean;
  onSave: () => void;
  onDraft: (words: string[]) => void;
  onComplete: () => void;
  onPrevious: () => void;
  onNext: () => void;
  notify: (text: string) => void;
}) {
  const { words, inputs, activeWord, setActiveWord, revealed, instantAnswer,
    celebrationId, speaking, composing, setComposing, inputRefs, practiceCardRef,
    unlockedThrough, correct, matches, matchedCount, wordStatuses, focusWord,
    changeWord, listen, toggleAnswer, clearInputs, handleWordKeyDown } = usePracticeViewModel({
    sentence, draft, sound, onDraft, onComplete, notify, autoPlay,
  });
  const goNext = () => {
    onDraft([]);
    onNext();
  };
  const enterNext = useRef({ goNext, correct });
  useEffect(() => {
    enterNext.current = { goNext, correct };
  });
  useEffect(() => {
    const onKeyDown = (event: KeyboardEvent) => {
      if (event.key !== "Enter" || event.repeat || event.isComposing) return;
      if (event.ctrlKey || event.altKey || event.metaKey || event.shiftKey) return;
      const target = event.target instanceof HTMLElement ? event.target : null;
      // Buttons/links handle Enter themselves; dialogs and inert regions are off-limits.
      if (target?.closest("button, a, select, textarea, [contenteditable], [role='dialog'], [inert]")) return;
      // In the word inputs Enter checks the word, so only advance once the sentence is complete.
      if (target?.closest("input") && !enterNext.current.correct) return;
      event.preventDefault();
      enterNext.current.goNext();
    };
    window.addEventListener("keydown", onKeyDown);
    return () => window.removeEventListener("keydown", onKeyDown);
  }, []);
  const saveButton = (
    <button
      key="save"
      className={`secondary-button save-button ${saved ? "saved" : ""}`}
      onClick={onSave}
      aria-pressed={saved}
    >
      <Bookmark size={17} fill={saved ? "currentColor" : "none"} />
      {saved ? "Đã lưu" : "Lưu"}
    </button>
  );
  const answerButton = (
    <button
      key="answer"
      className={`answer-button ${revealed ? "open" : ""}`}
      aria-expanded={revealed}
      aria-controls="answer-explanation"
      onClick={toggleAnswer}
    >
      <Lightbulb size={18} />
      {revealed ? "Ẩn đáp án" : "Đáp án"}
      <ChevronDown size={15} />
    </button>
  );

  return (
    <>
      {celebrationId > 0 && (
        <CelebrationConfetti key={celebrationId} anchorRef={practiceCardRef} />
      )}
      <div className="practice-workspace">
        <section
          ref={practiceCardRef}
          className={`practice-card ${correct ? "is-correct" : ""}`}
          aria-labelledby="translation-title"
        >
          {correct && (
            <span key={celebrationId} className="practice-cheer" aria-hidden="true">
              <Star size={15} fill="currentColor" strokeWidth={0} /> Tuyệt vời!
            </span>
          )}
          <div className="practice-prompt-content">
            <div className="prompt-top">
              <span className="prompt-label">
                <span>VI</span>DỊCH CÂU NÀY SANG TIẾNG ANH
              </span>
            </div>
            <h2 id="translation-title">{sentence.vi}</h2>
            <div className="word-entry">
              <div
                className={`word-inputs ${instantAnswer ? "instant-answer" : ""}`}
                role="group"
                aria-label="Bản dịch tiếng Anh"
                aria-describedby="typing-feedback"
              >
                {words.map((word, wordIndex) => {
                  const { correct: wordCorrect, showFeedback, progress: wordProgress } = wordStatuses[wordIndex];
                  return (
                    <div
                      className={`word-tile ${showFeedback ? "has-feedback" : ""} ${revealed ? "is-revealed" : ""} ${wordCorrect ? "is-matched" : ""}`}
                      style={
                        {
                          "--word-length": word.length,
                          "--word-progress": wordProgress,
                        } as CSSProperties
                      }
                      key={wordIndex}
                      onClick={() =>
                        focusWord(Math.min(wordIndex, unlockedThrough))
                      }
                    >
                      <span className="word-answer" aria-hidden="true">
                        {Array.from(word).map((character, characterIndex) => {
                          const visible =
                            revealed ||
                            wordCorrect ||
                            matches[wordIndex][characterIndex];
                          return (
                            <span
                              key={characterIndex}
                              className={
                                visible
                                  ? "revealed-character"
                                  : "hidden-character"
                              }
                            >
                              {visible ? character : "\u00a0"}
                            </span>
                          );
                        })}
                      </span>
                      <input
                        ref={(element) => {
                          inputRefs.current[wordIndex] = element;
                        }}
                        type="text"
                        value={inputs[wordIndex]}
                        disabled={wordIndex > unlockedThrough}
                        aria-label={`Từ ${wordIndex + 1} trên ${words.length}`}
                        aria-describedby="typing-feedback"
                        placeholder={
                          activeWord === wordIndex && !revealed ? "Gõ tiếng Anh" : ""
                        }
                        maxLength={2000}
                        spellCheck={false}
                        autoComplete="off"
                        autoCapitalize="off"
                        autoCorrect="off"
                        onFocus={() => setActiveWord(wordIndex)}
                        onCompositionStart={() => setComposing(true)}
                        onCompositionEnd={(event) => {
                          setComposing(false);
                          changeWord(wordIndex, event.currentTarget.value);
                        }}
                        onChange={(event) =>
                          changeWord(wordIndex, event.target.value, composing)
                        }
                        onPaste={(event) => {
                          const text = event.clipboardData.getData("text");
                          if (!/\s/.test(text)) return;
                          event.preventDefault();
                          changeWord(wordIndex, text);
                        }}
                        onKeyDown={(event) => handleWordKeyDown(wordIndex, event)}
                      />
                      <span className="word-progress" aria-hidden="true">
                        <span />
                      </span>
                    </div>
                  );
                })}
              </div>
              <div className="input-bottom">
                {correct && (
                  <span className="correct-label">
                    <CheckCheck size={15} />
                    Chính xác! Bạn làm tốt lắm.
                  </span>
                )}
                {inputs.some(Boolean) && (
                  <button
                    onClick={() => {
                      clearInputs();
                    }}
                  >
                    Viết lại
                  </button>
                )}
              </div>
              <p id="typing-feedback" className="sr-only" aria-live="polite">
                {correct
                  ? "Chính xác! Bạn đã viết đúng toàn bộ câu."
                  : `${matchedCount} ký tự khớp với câu mẫu.`}
              </p>
            </div>
          </div>
        </section>
        <aside
          className={`practice-notes ${revealed ? "has-explanation" : ""}`}
          aria-label="Nội dung cần nhớ"
        >
          <div className="practice-notes-label">
            <BookOpen size={14} />
            <span>NỘI DUNG CẦN NHỚ</span>
          </div>
          {revealed ? (
            <div id="answer-explanation" className="answer-explanation">
              <div className="explanation-text">
                <span>
                  <Lightbulb size={18} />
                </span>
                <div>
                  <strong>Vì sao viết như vậy?</strong>
                  <p>{sentence.explanation}</p>
                </div>
              </div>
            </div>
          ) : (
            <div className="practice-notes-empty">
              <span className="practice-notes-icon">
                <Lightbulb size={30} />
              </span>
              <h2>Hiểu câu, nhớ lâu.</h2>
              <p>
                Hoàn thành câu hoặc mở Đáp án để xem cách dùng từ và cấu trúc.
              </p>
            </div>
          )}
        </aside>
      </div>
      <div
        className="sentence-navigation"
        role="group"
        aria-label="Điều khiển bài học"
      >
        <div className="sentence-button-row">
          <button
            className="secondary-button previous-sentence"
            disabled={index === 0}
            aria-label="Câu trước"
            onClick={() => {
              onDraft([]);
              onPrevious();
            }}
          >
            <ChevronLeft size={17} />
            {mobile ? "Trước" : "Câu trước"}
          </button>
          <div className="practice-actions">
            <div className="listen-actions">
              <button
                className={`secondary-button ${speaking === "normal" ? "listening" : ""}`}
                onClick={() => listen(false)}
                aria-pressed={speaking === "normal"}
                aria-label={speaking === "normal" ? "Dừng nghe" : "Nghe lại"}
              >
                {speaking === "normal" ? (
                  <AudioLines size={17} />
                ) : (
                  <Volume2 size={17} />
                )}
                {speaking === "normal"
                  ? mobile
                    ? "Dừng"
                    : "Đang nghe…"
                  : mobile
                    ? "Nghe"
                    : "Nghe lại"}
              </button>
              <button
                className={`secondary-button ${speaking === "slow" ? "listening" : ""}`}
                onClick={() => listen(true)}
                aria-pressed={speaking === "slow"}
                aria-label={speaking === "slow" ? "Dừng nghe chậm" : "Nghe chậm"}
              >
                <Turtle size={19} />
                {speaking === "slow"
                  ? mobile
                    ? "Dừng"
                    : "Đang nghe chậm…"
                  : "Nghe chậm"}
              </button>
            </div>
            {mobile ? saveButton : answerButton}
            {mobile ? answerButton : saveButton}
          </div>
          <button
            className="primary-button next-sentence"
            aria-label={index === total - 1 ? "Xem kết quả" : "Câu tiếp theo"}
            aria-keyshortcuts="Enter"
            onClick={goNext}
          >
            <span className="next-sentence-label">
              {index === total - 1
                ? mobile
                  ? "Kết quả"
                  : "Xem kết quả"
                : mobile
                  ? "Tiếp"
                  : "Câu tiếp theo"}
              <ArrowRight size={17} />
            </span>
            {!mobile && (
              <kbd className="next-sentence-hint" aria-hidden="true">
                Nhấn enter
              </kbd>
            )}
          </button>
        </div>
      </div>
    </>
  );
}

function HelpDialog({
  onClose,
  returnFocusTo,
}: {
  onClose: () => void;
  returnFocusTo: HTMLElement | null;
}) {
  const closeRef = useRef<HTMLButtonElement>(null);
  useEffect(() => {
    closeRef.current?.focus();
    return () => returnFocusTo?.focus({ preventScroll: true });
  }, [returnFocusTo]);
  return (
    <div className="dialog-backdrop" onClick={onClose}>
      <section
        className="help-dialog"
        role="dialog"
        aria-modal="true"
        aria-labelledby="help-title"
        onClick={(event) => event.stopPropagation()}
        onKeyDown={(event) => {
          if (event.key === "Tab") {
            event.preventDefault();
            closeRef.current?.focus();
          }
        }}
      >
        <button
          className="icon-button close-dialog"
          ref={closeRef}
          aria-label="Đóng hướng dẫn"
          onClick={onClose}
        >
          <X size={21} />
        </button>
        <span className="help-icon">
          <BookOpen size={30} />
        </span>
        <div className="eyebrow">HỌC NHẸ NHÀNG, NHỚ DÀI LÂU</div>
        <h2 id="help-title">Một câu, bốn bước nhỏ.</h2>
        <ol>
          <li>
            <span>01</span>
            <div>
              <strong>Chọn điểm bắt đầu</strong>
              <p>Chọn cấp độ A1–C2, rồi mở một bài học 10 câu.</p>
            </div>
          </li>
          <li>
            <span>02</span>
            <div>
              <strong>Thử viết bằng tiếng Anh</strong>
              <p>
                Ký tự khớp đúng vị trí sẽ hiện dần bên dưới. Sửa chỗ sai để hoàn
                thiện câu mẫu.
              </p>
            </div>
          </li>
          <li>
            <span>03</span>
            <div>
              <strong>Nghe và hiểu</strong>
              <p>
                Nghe bình thường hoặc nghe chậm. Mở “Đáp án” để xem câu mẫu và
                giải thích.
              </p>
            </div>
          </li>
          <li>
            <span>04</span>
            <div>
              <strong>Giữ lại, ôn lại</strong>
              <p>
                Lưu câu bạn thích và ôn trong trang Đã lưu. Tiến độ được lưu
                trên trình duyệt này.
              </p>
            </div>
          </li>
        </ol>
        <p className="help-footnote">
          Có nhiều cách dịch đúng. Bài luyện này giúp bạn ghi nhớ một cách diễn
          đạt mẫu.
        </p>
      </section>
    </div>
  );
}

export default App;
