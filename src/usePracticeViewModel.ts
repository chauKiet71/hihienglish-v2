import { useEffect, useLayoutEffect, useRef, useState } from "react";
import type { KeyboardEvent } from "react";
import type { Sentence } from "./data/lessons";
import type { SentenceDraft } from "./lib/practice";
import { answerWords, initialWordInputs, insertWordText, isAnswerCorrect, isWordAnswerCorrect, matchedCharacters, normalizeAnswer } from "./lib/practice";
import { playCelebration, speak, stopSpeech } from "./lib/audio";

export function usePracticeViewModel({ sentence, draft, sound, onDraft, onComplete, notify, autoPlay = false }: {
  autoPlay?: boolean;
  sentence: Sentence;
  draft: SentenceDraft;
  sound: boolean;
  onDraft: (words: string[]) => void;
  onComplete: () => void;
  notify: (text: string) => void;
}) {
  const words = answerWords(sentence.en);
  const [inputs, setInputs] = useState(() =>
    initialWordInputs(draft, sentence.en),
  );
  const [activeWord, setActiveWord] = useState(0);
  const [revealed, setRevealed] = useState(false);
  const [instantAnswer, setInstantAnswer] = useState(false);
  const [celebrationId, setCelebrationId] = useState(0);
  const [speaking, setSpeaking] = useState<"normal" | "slow" | null>(null);
  const [composing, setComposing] = useState(false);
  const celebrated = useRef(false);
  const inputRefs = useRef<(HTMLInputElement | null)[]>([]);
  const practiceCardRef = useRef<HTMLElement>(null);
  const pendingFocus = useRef<number | null>(null);
  const firstIncomplete = words.findIndex(
    (word, index) => !isAnswerCorrect(inputs[index], word),
  );
  const unlockedThrough =
    firstIncomplete < 0 ? words.length - 1 : firstIncomplete;
  const correct = !composing && isWordAnswerCorrect(inputs, sentence.en);
  const matches = words.map((word, index) =>
    matchedCharacters(inputs[index], word),
  );
  const matchedCount = matches.flat().filter(Boolean).length;
  const wordStatuses = words.map((word, index) => {
    const correct = isAnswerCorrect(inputs[index], word);
    const typed = normalizeAnswer(inputs[index]);
    const expected = normalizeAnswer(word);
    const progress = revealed || correct ? 1 :
      matchedCharacters(typed, expected).filter(Boolean).length /
      Math.max(Array.from(expected).length, Array.from(typed).length, 1);
    return { correct, showFeedback: revealed || correct || inputs[index].length > 0, progress };
  });

  useEffect(() => {
    inputRefs.current[unlockedThrough]?.focus({ preventScroll: true });
    // Practice is keyed by sentence ID: start after the previous sentence's cleanup.
    const timer = autoPlay ? window.setTimeout(() => listen(false, false), 0) : undefined;
    return () => {
      window.clearTimeout(timer);
      stopSpeech();
    };
  }, []);

  useLayoutEffect(() => {
    if (pendingFocus.current === null) return;
    if (pendingFocus.current === -1) {
      inputRefs.current.find(field => field === document.activeElement)?.blur();
    } else {
      focusWord(pendingFocus.current);
    }
    pendingFocus.current = null;
  }, [inputs]);

  function focusWord(index: number, atEnd = false) {
    const field = inputRefs.current[index];
    if (!field || field.disabled) return;
    field.focus();
    if (atEnd) field.setSelectionRange(field.value.length, field.value.length);
  }

  function checkInputs(values: string[], isComposing = false) {
    setInputs(values);
    const complete = !isComposing && isWordAnswerCorrect(values, sentence.en);
    if (complete) pendingFocus.current = -1;
    onDraft(complete ? [] : values);
    if (complete && !celebrated.current) {
      celebrated.current = true;
      setRevealed(true);
      celebrate();
      onComplete();
    }
  }

  function celebrate() {
    setCelebrationId((previous) => previous + 1);
    if (sound) playCelebration();
  }

  function changeWord(index: number, value: string, isComposing = false) {
    setInstantAnswer(false);
    const values =
      /\s/.test(value) && !isComposing
        ? insertWordText(inputs, index, value)
        : inputs.map((word, position) => (position === index ? value : word));
    pendingFocus.current = null;
    if (!isComposing && isAnswerCorrect(values[index], words[index])) {
      const next = words.findIndex(
        (word, position) => !isAnswerCorrect(values[position], word),
      );
      pendingFocus.current = next < 0 ? null : next;
    }
    checkInputs(values, isComposing);
  }

  function listen(slow: boolean, showStatus = true) {
    const mode = slow ? "slow" : "normal";
    if (speaking === mode) {
      stopSpeech();
      setSpeaking(null);
      return;
    }
    if (showStatus) setSpeaking(mode);
    const started = speak(
      sentence.en,
      slow,
      () => setSpeaking(null),
      () => {
        setSpeaking(null);
        notify(
          "Chưa phát được giọng đọc. Hãy kiểm tra giọng tiếng Anh trên thiết bị rồi thử lại.",
        );
      },
      sentence.id,
    );
    if (!started) {
      setSpeaking(null);
      notify(
        "Trình duyệt này chưa hỗ trợ giọng đọc. Hãy mở bằng Chrome, Edge hoặc Safari.",
      );
    }
  }

  function toggleAnswer() {
    if (!revealed) celebrate();
    setInstantAnswer(true);
    setRevealed(!revealed);
  }

  function clearInputs() {
    pendingFocus.current = 0;
    checkInputs(words.map(() => ""));
    celebrated.current = false;
  }

  function handleWordKeyDown(index: number, event: KeyboardEvent<HTMLInputElement>) {
    if (event.nativeEvent.isComposing || composing) return;
    const field = event.currentTarget;
    const word = words[index];
    if (event.key === " " || event.key === "Enter") {
      event.preventDefault();
      if (isAnswerCorrect(field.value, word)) focusWord(index + 1);
    } else if (
      (event.key === "Backspace" && !field.value) ||
      (event.key === "ArrowLeft" && field.selectionStart === 0 && field.selectionEnd === 0)
    ) {
      if (index > 0) {
        event.preventDefault();
        focusWord(index - 1, true);
      }
    } else if (
      event.key === "ArrowRight" &&
      field.selectionStart === field.value.length &&
      field.selectionEnd === field.value.length
    ) {
      if (isAnswerCorrect(field.value, word) && index < words.length - 1) {
        event.preventDefault();
        focusWord(index + 1);
      }
    }
  }

  return { words, inputs, activeWord, setActiveWord, revealed, instantAnswer,
    celebrationId, speaking, composing, setComposing, inputRefs, practiceCardRef,
    unlockedThrough, correct, matches, matchedCount, wordStatuses,
    focusWord, changeWord, listen, toggleAnswer, clearInputs, handleWordKeyDown };
}
