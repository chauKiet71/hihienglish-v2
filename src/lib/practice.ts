/** Match one character at its expected position; mismatches stay hidden. */
export function matchedCharacters(input: string, answer: string): boolean[] {
  const typed = Array.from(
    input.normalize("NFC").replace(/[‘’]/g, "'").replace(/[“”]/g, '"'),
  );
  return Array.from(answer.normalize("NFC").replace(/[‘’]/g, "'").replace(/[“”]/g, '"')).map(
    (character, index) =>
      character.toLocaleLowerCase("en") ===
      typed[index]?.toLocaleLowerCase("en"),
  );
}

/** Case, surrounding whitespace, smart quotes, terminal punctuation, periods and commas are forgiving. */
export function normalizeAnswer(value: string): string {
  return value
    .normalize("NFC")
    .toLocaleLowerCase("en")
    .replace(/[‘’]/g, "'")
    .replace(/[“”]/g, '"')
    .replace(/[.,]/g, "")
    .trim()
    .replace(/\s+/g, " ")
    .replace(/[!?]+$/, "");
}

export function isAnswerCorrect(input: string, answer: string): boolean {
  const expected = normalizeAnswer(answer);
  // A word made only of punctuation (e.g. "...") must still be typed as-is.
  if (!expected) return input.trim().length > 0 && input.trim() === answer.trim();
  return normalizeAnswer(input) === expected;
}

export type SentenceDraft = string | string[];

export function answerWords(answer: string): string[] {
  return answer.trim().split(/\s+/);
}

/** Empty cells and extra words must not disappear during sentence normalization. */
export function isWordAnswerCorrect(values: string[], answer: string): boolean {
  return (
    values.length === answerWords(answer).length &&
    values.every(
      (value) => value.trim().length > 0 && !/\s/.test(value.trim()),
    ) &&
    isAnswerCorrect(values.join(" "), answer)
  );
}

/** Restore unfinished cells, including gaps; support drafts from the old single input. */
export function initialWordInputs(
  draft: SentenceDraft,
  answer: string,
): string[] {
  const count = answerWords(answer).length;
  if (typeof draft === "string" && isAnswerCorrect(draft, answer))
    return Array(count).fill("");
  const values = typeof draft === "string" ? draft.trim().split(/\s+/) : draft;
  if (isWordAnswerCorrect(values, answer)) return Array(count).fill("");
  return Array.from({ length: count }, (_, index) =>
    index === count - 1 ? values.slice(index).join(" ") : (values[index] ?? ""),
  );
}

/** Distribute pasted sentences across cells without silently dropping extra words. */
export function insertWordText(
  values: string[],
  index: number,
  text: string,
): string[] {
  const next = [...values];
  const parts = text.trim().split(/\s+/);
  for (
    let offset = 0;
    offset < parts.length && index + offset < next.length;
    offset++
  ) {
    const position = index + offset;
    next[position] =
      position === next.length - 1
        ? parts.slice(offset).join(" ")
        : parts[offset];
  }
  return next;
}

export function localDateKey(date = new Date()): string {
  return `${date.getFullYear()}-${String(date.getMonth() + 1).padStart(2, "0")}-${String(date.getDate()).padStart(2, "0")}`;
}

export function currentStreak(days: string[], now = new Date()): number {
  const dates = new Set(days);
  const cursor = new Date(now.getFullYear(), now.getMonth(), now.getDate(), 12);
  if (!dates.has(localDateKey(cursor))) cursor.setDate(cursor.getDate() - 1);
  let count = 0;
  while (dates.has(localDateKey(cursor))) {
    count++;
    cursor.setDate(cursor.getDate() - 1);
  }
  return count;
}
