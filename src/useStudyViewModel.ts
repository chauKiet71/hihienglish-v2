import { useCallback, useEffect, useLayoutEffect, useRef, useState } from "react";
import { lessons, levels, sentenceById } from "./data/lessons";
import type { Lesson, Level, Sentence } from "./data/lessons";
import { currentStreak, localDateKey } from "./lib/practice";
import { stopSpeech } from "./lib/audio";
import { initialStudyState, loadStudyState, normalizeStudyState, STORAGE_KEY } from "./lib/storage";
import type { StudyState } from "./lib/storage";
import { appRequest } from "./lib/auth";
import type { AppUser } from "./lib/auth";
import { useContentAccessViewModel } from "./useContentAccessViewModel";
import { canStudySentence } from "./lib/contentAccess";
import { lessonBySentenceId } from "./data/lessons";
import { useOverlayScrollLock } from "./lib/useOverlayScrollLock";
import { clearAccountDisplay, readAccountDisplay, writeAccountDisplay } from "./lib/accountDisplay";

type Page = "lessons" | "topicLessons" | "saved" | "progress" | "practice" | "upgrade" | "profile" | "leaderboard";
const PATH_PAGES: Record<string, Page> = { "/upgrade": "upgrade", "/profile": "profile", "/leaderboard": "leaderboard" };
function topicFromPath(pathname: string): { level: Level; number: number } | null {
  const match = /^\/lessons\/(a1|a2|b1|b2|c1|c2)\/(\d+)\/?$/i.exec(pathname);
  if (!match) return null;
  const number = Number(match[2]);
  return Number.isSafeInteger(number) && number > 0
    ? { level: match[1].toUpperCase() as Level, number }
    : null;
}
type PracticeSession = {
  lesson: Lesson;
  sentences: Sentence[];
  review: boolean;
  returnToTopic: boolean;
};
const accountCacheKey = (id: string) => `hihi-english-account-${id}`;
function pendingAccountStudy(id: string): StudyState | null {
  try {
    const raw = localStorage.getItem(accountCacheKey(id));
    if (!raw) return null;
    const value: unknown = JSON.parse(raw);
    if (!value || typeof value !== "object" || !("study" in value) || !value.study || typeof value.study !== "object") return null;
    return normalizeStudyState(value.study);
  } catch { return null; }
}

export function useStudyViewModel() {
  const [loaded] = useState(loadStudyState);
  const [study, setStudy] = useState<StudyState>(loaded.state);
  const guestStudy = useRef<StudyState>(loaded.state);
  const syncQueue = useRef<Promise<unknown>>(Promise.resolve());
  const [authUser, setAuthUser] = useState<AppUser | null>(null);
  const [cachedAccount, setCachedAccount] = useState(readAccountDisplay);
  const authRevision = useRef(0);
  const contentAccess = useContentAccessViewModel(authUser?.id);
  const [authChecked, setAuthChecked] = useState(false);
  const [authOpen, setAuthOpen] = useState(false);
  const [proRequired, setProRequired] = useState<string | null>(null);
  const [pendingImport, setPendingImport] = useState(false);
  const [syncReady, setSyncReady] = useState(false);
  const [syncStatus, setSyncStatus] = useState<"pending" | "syncing" | "synced" | "error">("pending");
  const syncRevision = useRef(0);
  const [storageError, setStorageError] = useState(loaded.unavailable);
  const [initialTopic] = useState(() => topicFromPath(window.location.pathname));
  const [page, setPage] = useState<Page>(() => initialTopic ? "topicLessons" : PATH_PAGES[window.location.pathname] ?? "lessons");
  const [level, setLevel] = useState<Level>(() => initialTopic?.level ?? "A1");
  const [topicNumber, setTopicNumber] = useState<number | null>(() => initialTopic?.number ?? null);
  const [isMobile, setIsMobile] = useState(
    () => window.matchMedia("(max-width: 760px)").matches,
  );
  const [helpOpen, setHelpOpen] = useState(false);
  const [toast, setToast] = useState("");
  const [session, setSession] = useState<PracticeSession | null>(null);
  const [sentenceIndex, setSentenceIndex] = useState(0);
  const [autoPlaySentence, setAutoPlaySentence] = useState(false);
  const [summary, setSummary] = useState(false);
  const mainRef = useRef<HTMLElement>(null);
  const helpReturnFocusRef = useRef<HTMLElement | null>(null);

  useOverlayScrollLock(helpOpen || authOpen || pendingImport || proRequired !== null);

  const acceptAccount = useCallback((user: AppUser) => {
    authRevision.current++;
    writeAccountDisplay(user);
    setCachedAccount(user);
    setAuthUser(user);
    setAuthChecked(true);
    setSyncStatus("pending");
    setAuthOpen(false);
    const pending = pendingAccountStudy(user.id);
    if (pending) {
      setStudy(pending);
      setSyncReady(true);
    } else if (user.study) {
      setStudy(normalizeStudyState(user.study));
      setSyncReady(true);
    } else if (guestStudy.current.customSentences?.length || guestStudy.current.completed.length || guestStudy.current.saved.length || guestStudy.current.days.length || Object.keys(guestStudy.current.drafts).length || Object.keys(guestStudy.current.positions).length || guestStudy.current.lastLesson) {
      setSyncReady(false);
      setPendingImport(true);
    } else {
      setStudy(initialStudyState);
      setSyncReady(true);
    }
  }, []);

  useEffect(() => {
    let active = true;
    const revision = authRevision.current;
    appRequest<{ user: AppUser | null }>("me").then(({ user }) => {
      if (!active || revision !== authRevision.current) return;
      if (user) acceptAccount(user);
      else { clearAccountDisplay(); setCachedAccount(null); }
    }).catch(() => { /* Guest study remains available while API is offline. */ })
      .finally(() => { if (active) setAuthChecked(true); });
    return () => { active = false; };
  }, [acceptAccount]);

  useEffect(() => {
    if (authUser) writeAccountDisplay(authUser);
  }, [authUser]);

  useEffect(() => {
    if (!authUser || !syncReady) return;
    const key = accountCacheKey(authUser.id);
    const revision = crypto.randomUUID();
    const requestRevision = ++syncRevision.current;
    setSyncStatus("pending");
    try { localStorage.setItem(key, JSON.stringify({ study, revision })); }
    catch { setStorageError(true); }
    const timer = window.setTimeout(() => {
      if (requestRevision === syncRevision.current) setSyncStatus("syncing");
      syncQueue.current = syncQueue.current.catch(() => undefined).then(() =>
        appRequest("progress", { userId: authUser.id, study }),
      ).then(() => {
        if (requestRevision === syncRevision.current) setSyncStatus("synced");
        try {
          const latest = JSON.parse(localStorage.getItem(key) || "null");
          if (latest?.revision === revision) localStorage.removeItem(key);
        } catch { /* The next save can retry. */ }
      }).catch(() => { if (requestRevision === syncRevision.current) setSyncStatus("error"); setToast("Chưa đồng bộ được tiến độ. Tiến độ vẫn được giữ trên thiết bị này."); });
    }, 800);
    return () => clearTimeout(timer);
  }, [study, authUser, syncReady]);

  useLayoutEffect(() => {
    window.scrollTo({ top: 0, behavior: "instant" });
  }, [page, session]);

  useEffect(() => {
    const media = window.matchMedia("(max-width: 760px)");
    const change = () => setIsMobile(media.matches);
    media.addEventListener("change", change);
    return () => media.removeEventListener("change", change);
  }, []);

  useEffect(() => {
    const syncRoute = () => {
      stopSpeech();
      const topic = topicFromPath(window.location.pathname);
      if (topic) {
        setLevel(topic.level);
        setTopicNumber(topic.number);
        setPage("topicLessons");
      } else {
        setTopicNumber(null);
        setPage(PATH_PAGES[window.location.pathname] ?? "lessons");
      }
    };
    window.addEventListener("popstate", syncRoute);
    return () => window.removeEventListener("popstate", syncRoute);
  }, []);
  useEffect(() => {
    if (authUser) return;
    guestStudy.current = study;
    try {
      localStorage.setItem(STORAGE_KEY, JSON.stringify(study));
    } catch {
      setStorageError(true);
    }
  }, [study, authUser]);
  useEffect(() => {
    if (!toast) return;
    const timer = window.setTimeout(() => setToast(""), 3200);
    return () => clearTimeout(timer);
  }, [toast]);
  useEffect(() => {
    if (!helpOpen) return;
    const close = (event: KeyboardEvent) => {
      if (event.key === "Escape") setHelpOpen(false);
    };
    window.addEventListener("keydown", close);
    return () => window.removeEventListener("keydown", close);
  }, [helpOpen]);

  useEffect(() => {
    if (!session || page !== "practice") return;
    const snapshot = contentAccess.snapshot;
    const restricted = session.sentences.some(sentence => {
      const owner = lessonBySentenceId.get(sentence.id);
      return owner && (!snapshot || !canStudySentence(snapshot, owner, sentence));
    });
    if (restricted) {
      stopSpeech(); setSession(null); setPage("saved");
      setToast(snapshot ? "Quyền truy cập đã thay đổi. Nội dung này cần Pro." : "Chưa xác nhận được quyền truy cập. Vui lòng thử lại.");
    }
  }, [contentAccess.snapshot, session, page]);

  const completedSet = new Set([...study.completed, ...(study.customCompleted ?? [])]);
  const streak = currentStreak(study.days);
  const completedLessons = lessons.filter((item) =>
    item.sentences.every((sentence) => completedSet.has(sentence.id)),
  ).length;
  const levelProgress = levels.map((item) => {
    const sentences = lessons
      .filter((entry) => entry.level === item.id)
      .flatMap((entry) => entry.sentences);
    return {
      id: item.id,
      name: item.name,
      completed: sentences.filter((sentence) => completedSet.has(sentence.id)).length,
      total: sentences.length,
    };
  });
  const totalSentences = levelProgress.reduce((sum, item) => sum + item.total, 0);
  const lastLesson = lessons.find((item) => item.id === study.lastLesson);
  const currentLevel = levels.find((item) => item.id === level)!;

  function openHelp() {
    helpReturnFocusRef.current = page === "practice"
      ? document.querySelector<HTMLButtonElement>(".study-help-button")
      : (document.activeElement as HTMLElement | null);
    setHelpOpen(true);
  }

  function navigate(next: Page) {
    stopSpeech();
    const destination = next === "upgrade" ? "/upgrade" : next === "profile" ? "/profile" : next === "leaderboard" ? "/leaderboard" : next === "topicLessons" && topicNumber !== null ? `/lessons/${level.toLowerCase()}/${topicNumber}` : "/";
    if (window.location.pathname !== destination) window.history.pushState(null, "", destination);
    if (next === "lessons") setTopicNumber(null);
    setPage(next);
    window.scrollTo({ top: 0, behavior: "instant" });
  }

  function openTopic(number: number) {
    const destination = `/lessons/${level.toLowerCase()}/${number}`;
    window.history.pushState(null, "", destination);
    setTopicNumber(number);
    setPage("topicLessons");
    window.scrollTo({ top: 0, behavior: "instant" });
  }

  function openProfile() {
    if (!authChecked) return;
    if (authUser) navigate("profile");
    else setAuthOpen(true);
  }

  async function startLesson(item: Lesson, index?: number) {
    stopSpeech();
    let allowed: Sentence[];
    try { const snapshot = await contentAccess.refresh(); allowed = item.sentences.filter(sentence => canStudySentence(snapshot, item, sentence)); }
    catch { setToast("Chưa kiểm tra được quyền học. Hãy kiểm tra kết nối và thử lại."); return; }
    if (!allowed.length) { setProRequired(item.title); return; }
    const requested = item.sentences[index ?? study.positions[item.id] ?? 0];
    const allowedIndex = Math.max(0, allowed.findIndex(sentence => sentence.id === requested?.id));
    setSession({ lesson: item, sentences: allowed, review: false, returnToTopic: page === "topicLessons" });
    setSentenceIndex(allowedIndex);
    setAutoPlaySentence(true);
    setSummary(false);
    setPage("practice");
    setStudy((previous) => ({ ...previous, lastLesson: item.id }));
    window.scrollTo({ top: 0, behavior: "instant" });
  }

  async function startReview(sentences: Sentence[]) {
    if (!sentences.length) return;
    if (sentences.some(sentence => !sentence.id.startsWith("custom-"))) {
      try { const snapshot = await contentAccess.refresh();
        const originalCount = sentences.length;
        sentences = sentences.filter(sentence => { const lesson = lessonBySentenceId.get(sentence.id); return lesson ? canStudySentence(snapshot, lesson, sentence) : sentence.id.startsWith("custom-"); });
        if (!sentences.length) { setProRequired("Các câu bạn muốn luyện lại"); return; }
        if (sentences.length < originalCount) setToast("Đã bỏ qua các câu Pro chưa được mở khóa.");
      } catch { setToast("Chưa kiểm tra được quyền học. Hãy thử lại khi có kết nối."); return; }
    }
    stopSpeech();
    const owner = lessons.find((item) =>
      item.sentences.some((sentence) => sentence.id === sentences[0].id),
    ) ?? { id: "custom-review", level: "A1" as const, title: "Câu của tôi", subtitle: "Luyện tập câu cá nhân", icon: "book" as const, color: "mint", grammar: "Câu của tôi", sentences };
    setSession({ lesson: owner, sentences, review: true, returnToTopic: false });
    setSentenceIndex(0);
    setAutoPlaySentence(false);
    setSummary(false);
    setPage("practice");
    window.scrollTo({ top: 0, behavior: "instant" });
  }

  function exitPractice() {
    if (!session) return;
    navigate(session.review ? "saved" : session.returnToTopic ? "topicLessons" : "lessons");
  }

  function toggleSaved(id: string) {
    const exists = study.saved.includes(id);
    setStudy((previous) => ({
      ...previous,
      saved: exists
        ? previous.saved.filter((item) => item !== id)
        : [...previous.saved, id],
    }));
    setToast(exists ? "Đã bỏ lưu câu này." : "Đã thêm vào bộ sưu tập của bạn.");
  }

  function completeSentence(id: string) {
    setStudy((previous) => ({
      ...previous,
      customCompleted: id.startsWith("custom-") ? [...new Set([...(previous.customCompleted ?? []), id])] : previous.customCompleted,
      completed: id.startsWith("custom-") || previous.completed.includes(id)
        ? previous.completed
        : [...previous.completed, id],
      days: previous.days.includes(localDateKey())
        ? previous.days
        : [...previous.days, localDateKey()],
    }));
  }

  function moveSentence(index: number) {
    if (!session || !session.sentences[index] || index === sentenceIndex) return;
    stopSpeech();
    setAutoPlaySentence(true);
    setSentenceIndex(index);
    if (session && !session.review)
      setStudy((previous) => ({
        ...previous,
        positions: { ...previous.positions, [session.lesson.id]: Math.max(0, session.lesson.sentences.findIndex(sentence => sentence.id === session.sentences[index]?.id)) },
      }));
  }

  function selectSentence(index: number) {
    setSummary(false);
    moveSentence(index);
  }

  function nextSentence() {
    if (!session) return;
    if (sentenceIndex === session.sentences.length - 1) {
      setSummary(true);
      stopSpeech();
    } else moveSentence(sentenceIndex + 1);
  }

  function toggleSound() {
    setStudy(previous => ({ ...previous, sound: !previous.sound }));
  }

  function saveDraft(text: string[]) {
    if (!session) return;
    const id = session.sentences[sentenceIndex].id;
    setStudy(previous => ({ ...previous, drafts: { ...previous.drafts, [id]: text } }));
  }

  async function logout() {
    await appRequest("logout", {});
    authRevision.current++;
    clearAccountDisplay(authUser?.id);
    setCachedAccount(null);
    syncRevision.current++;
    setAuthUser(null);
    setSyncReady(false);
    setSyncStatus("pending");
    setStudy(guestStudy.current);
    navigate("lessons");
    setToast("Đã đăng xuất. Tiến độ trên thiết bị này vẫn sẵn sàng.");
  }

  function chooseImport(importLocal: boolean) {
    setStudy(importLocal ? guestStudy.current : initialStudyState);
    setPendingImport(false);
    setSyncReady(true);
    setToast(importLocal ? "Đã đưa tiến độ trên thiết bị vào tài khoản." : "Đã bắt đầu tiến độ mới cho tài khoản.");
  }

  const topics = Array.from(new Map(lessons
    .filter(item => item.level === level)
    .map(item => [item.topicNumber ?? 1, item.topic ?? "Bài học hiện có"] as const))
    .entries()).map(([number, name]) => ({ number, name }));
  const currentTopic = topics.find(item => item.number === topicNumber);
  const filteredLessons = lessons
    .filter(
      (item) =>
        item.level === level &&
        topicNumber !== null &&
        (item.topicNumber ?? 1) === topicNumber,
    );
  const savedSentences = [...study.saved.map((id) => sentenceById.get(id)!).filter(Boolean), ...(study.customSentences ?? [])];

  return {
    displayUser: authUser ?? cachedAccount,
    study, setStudy, authUser, setAuthUser, authChecked, authOpen, setAuthOpen, syncStatus,
    pendingImport, setPendingImport, storageError, page, level, setLevel, topicNumber, setTopicNumber, topics, currentTopic,
    isMobile,
    helpOpen, setHelpOpen, toast, setToast, session, setSession,
    sentenceIndex, setSentenceIndex, autoPlaySentence, summary, setSummary, mainRef,
    helpReturnFocusRef, acceptAccount, completedSet, streak, completedLessons, levelProgress, totalSentences,
    lastLesson, currentLevel, openHelp, navigate, openTopic, openProfile, startLesson, startReview, exitPractice,
    toggleSaved, completeSentence, moveSentence, selectSentence, nextSentence,
    toggleSound, saveDraft, logout, chooseImport,
    filteredLessons, savedSentences, contentAccess, proRequired, setProRequired,
  };
}
