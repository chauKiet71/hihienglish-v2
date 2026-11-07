"""Check manual lesson content and identify the next missing lesson."""

import json
import sys
from pathlib import Path

sys.stdout.reconfigure(encoding="utf-8")
sys.path.insert(0, str(Path(__file__).parent))
from generate_lesson_sentences import load_catalog, validate

ROOT = Path(__file__).resolve().parents[1]
catalog = load_catalog()
valid = 0
invalid = []
missing = []

for lesson in catalog:
    path = ROOT / "content" / "lessons" / lesson["level"].lower() / f"{lesson['id']}.json"
    if not path.exists():
        missing.append(lesson)
        continue
    try:
        data = json.loads(path.read_text(encoding="utf-8"))
        if data.get("id") != lesson["id"] or data.get("title") != lesson["title"]:
            raise ValueError("Lesson metadata mismatch")
        if [row.get("id") for row in data["sentences"]] != [f"{lesson['id']}-{i:02d}" for i in range(1, 21)]:
            raise ValueError("Sentence IDs are missing or out of order")
        validate({"sentences": [{key: row[key] for key in ("vi", "en", "explanation")} for row in data["sentences"]]}, lesson)
        valid += 1
    except (ValueError, KeyError, TypeError) as error:
        invalid.append((lesson["id"], str(error)))

print(f"Valid: {valid}/1800 lessons; {valid * 20}/36000 sentences")
print(f"Missing: {len(missing)}; invalid: {len(invalid)}")
if missing:
    next_lesson = missing[0]
    print(f"Next: {next_lesson['id']} — {next_lesson['title']} ({next_lesson['topic']})")
for lesson_id, error in invalid[:20]:
    print(f"Invalid {lesson_id}: {error}")
if invalid:
    raise SystemExit(1)
