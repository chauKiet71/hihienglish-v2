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
