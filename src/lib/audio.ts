let context: AudioContext | undefined;
let recording: HTMLAudioElement | undefined;

export function playCelebration() {
  try {
    context ??= new AudioContext();
    const audio = context;
    void audio
      .resume()
      .then(() => {
        [523.25, 659.25, 783.99, 1046.5].forEach((frequency, index) => {
          const oscillator = audio.createOscillator();
          const gain = audio.createGain();
          const start = audio.currentTime + index * 0.095;
          oscillator.type = "sine";
          oscillator.frequency.value = frequency;
          gain.gain.setValueAtTime(0, start);
          gain.gain.linearRampToValueAtTime(0.13, start + 0.015);
          gain.gain.exponentialRampToValueAtTime(0.001, start + 0.32);
          oscillator.connect(gain);
          gain.connect(audio.destination);
          oscillator.start(start);
          oscillator.stop(start + 0.35);
        });
      })
      .catch(() => {
        /* Audio may be restricted by device settings. */
      });
  } catch {
    /* Practice still works when Web Audio is unavailable. */
  }
}

export type FanfareKind = "perfect" | "good" | "partial";

/**
 * Lesson-summary fanfare: a quick rising arpeggio, a held chord and (for a perfect lesson)
 * a sparkle shimmer. Bigger results get a longer, brighter tune.
 */
export function playLessonFanfare(kind: FanfareKind) {
  try {
    context ??= new AudioContext();
    const audio = context;
    void audio
      .resume()
      .then(() => {
        const master = audio.createGain();
        master.gain.value = 0.9;
        const compressor = audio.createDynamicsCompressor();
        master.connect(compressor);
        compressor.connect(audio.destination);
        const t0 = audio.currentTime + 0.02;

        const note = (frequency: number, start: number, length: number, volume: number, type: OscillatorType = "triangle") => {
          const oscillator = audio.createOscillator();
          const gain = audio.createGain();
          oscillator.type = type;
          oscillator.frequency.value = frequency;
          gain.gain.setValueAtTime(0, start);
          gain.gain.linearRampToValueAtTime(volume, start + 0.02);
          gain.gain.exponentialRampToValueAtTime(0.001, start + length);
          oscillator.connect(gain);
          gain.connect(master);
          oscillator.start(start);
          oscillator.stop(start + length + 0.05);
        };

        const tunes: Record<FanfareKind, { run: number[]; chord: number[]; step: number; hold: number }> = {
          // C major: C5 E5 G5 C6 E6 → C major chord with high C
          perfect: { run: [523.25, 659.25, 783.99, 1046.5, 1318.51], chord: [523.25, 659.25, 783.99, 1046.5], step: 0.085, hold: 1.5 },
          good: { run: [392, 523.25, 659.25, 783.99], chord: [523.25, 659.25, 783.99], step: 0.1, hold: 1.0 },
          // Gentle, encouraging lift
          partial: { run: [659.25, 783.99, 1046.5], chord: [659.25, 1046.5], step: 0.13, hold: 0.7 },
        };
        const tune = tunes[kind];
        tune.run.forEach((frequency, index) => {
          note(frequency, t0 + index * tune.step, 0.28, 0.12);
          note(frequency * 2, t0 + index * tune.step, 0.18, 0.025, "sine");
        });
        const chordAt = t0 + tune.run.length * tune.step + 0.04;
        tune.chord.forEach(frequency => note(frequency, chordAt, tune.hold, 0.08));
        tune.chord.forEach(frequency => note(frequency / 2, chordAt, tune.hold * 0.8, 0.035, "sine"));

        if (kind === "perfect") {
          [2093, 2637.02, 3135.96, 2637.02, 3520, 4186.01].forEach((frequency, index) => {
            note(frequency, chordAt + 0.12 + index * 0.07, 0.22, 0.03, "sine");
          });
        }
      })
      .catch(() => {
        /* Audio may be restricted by device settings. */
      });
  } catch {
    /* The summary still works when Web Audio is unavailable. */
  }
}

export function stopSpeech() {
  if (recording) {
    recording.pause();
    recording.currentTime = 0;
    recording = undefined;
  }
  if ("speechSynthesis" in window) window.speechSynthesis.cancel();
}

export function speak(
  text: string,
  slow: boolean,
  onEnd: () => void,
  onError: () => void,
  sentenceId?: string,
): boolean {
  stopSpeech();
  if (sentenceId && /^[a-z][0-9]-[0-9]{2}-[0-9]{2}-[0-9]{2}$/.test(sentenceId)) {
    const audio = new Audio(`/audio/lessons/${sentenceId}.mp3`);
    recording = audio;
    audio.playbackRate = slow ? 0.75 : 1;
    audio.onended = () => { if (recording === audio) recording = undefined; onEnd(); };
    let failed = false;
    const fallback = () => {
      if (failed || recording !== audio) return;
      failed = true;
      recording = undefined;
      if (!speak(text, slow, onEnd, onError)) onError();
    };
    audio.onerror = fallback;
    void audio.play().catch(fallback);
    return true;
  }
  if (!("speechSynthesis" in window)) return false;
  const utterance = new SpeechSynthesisUtterance(text);
  utterance.lang = "en-US";
  const voices = window.speechSynthesis.getVoices();
  utterance.voice =
    voices.find((voice) => voice.lang === "en-US") ??
    voices.find((voice) => voice.lang.startsWith("en")) ??
    null;
  utterance.rate = slow ? 0.65 : 0.9;
  utterance.onend = onEnd;
  utterance.onerror = (event) => {
    if (event.error !== "interrupted" && event.error !== "canceled") onError();
  };
  window.speechSynthesis.speak(utterance);
  return true;
}
