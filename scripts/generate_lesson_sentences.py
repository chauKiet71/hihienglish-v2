"""Generate the 1,800 lesson JSON files from docs/danh-muc-bai-hoc-a1-c2.md.

Usage:
  python scripts/generate_lesson_sentences.py --dry-run
  OPENAI_API_KEY=... python scripts/generate_lesson_sentences.py --limit 1
  OPENAI_API_KEY=... python scripts/generate_lesson_sentences.py

The script resumes by skipping valid existing files. It never writes partial lessons.
"""

import argparse
import json
import os
import re
import sys
import time
from pathlib import Path
from urllib.error import HTTPError, URLError
from urllib.request import Request, urlopen

ROOT = Path(__file__).resolve().parents[1]
CATALOG = ROOT / "docs" / "danh-muc-bai-hoc-a1-c2.md"
OUTPUT = ROOT / "content" / "lessons"
API_URL = "https://api.openai.com/v1/responses"


def load_catalog():
    level = topic = None
    topic_number = None
    lessons = []
    for line in CATALOG.read_text(encoding="utf-8").splitlines():
        if match := re.fullmatch(r"## (A1|A2|B1|B2|C1|C2)", line):
            level = match.group(1)
        elif match := re.fullmatch(r"### (\d{2})\. (.+)", line):
            topic_number, topic = int(match.group(1)), match.group(2)
        elif match := re.fullmatch(r"(\d{1,2})\. (.+)", line):
            if level is None or topic is None:
                raise ValueError("Lesson appears before its level or topic")
            lesson_number = int(match.group(1))
            lessons.append({
                "id": f"{level.lower()}-{topic_number:02d}-{lesson_number:02d}",
                "level": level,
                "topicNumber": topic_number,
                "topic": topic,
                "lessonNumber": lesson_number,
                "title": match.group(2),
            })
    if len(lessons) != 1800 or len({lesson["id"] for lesson in lessons}) != 1800:
        raise ValueError(f"Expected 1,800 unique lessons, found {len(lessons)}")
    return lessons


def validate(data, lesson):
    if not isinstance(data, dict) or not isinstance(data.get("sentences"), list):
        raise ValueError("Missing sentences list")
    rows = data["sentences"]
    if len(rows) != 20:
        raise ValueError(f"Expected 20 sentences, received {len(rows)}")
    for index, row in enumerate(rows, 1):
        if not isinstance(row, dict) or set(row) != {"vi", "en", "explanation"}:
            raise ValueError(f"Invalid fields in sentence {index}")
        if any(not isinstance(value, str) or len(value.strip()) < 2 for value in row.values()):
            raise ValueError(f"Empty or too short field in sentence {index}")
    if len({row["vi"].casefold() for row in rows}) != 20:
        raise ValueError("Repeated Vietnamese sentence")
    if len({row["en"].casefold() for row in rows}) != 20:
        raise ValueError("Repeated English sentence")
    return {
        **lesson,
        "sentences": [
            {"id": f"{lesson['id']}-{index:02d}", **row}
            for index, row in enumerate(rows, 1)
        ],
    }


def extract_text(response):
    if response.get("status") != "completed":
        raise ValueError(f"Response status: {response.get('status')}")
    chunks = []
    for item in response.get("output", []):
        for content in item.get("content", []):
            if content.get("type") == "output_text":
                chunks.append(content["text"])
    if not chunks:
        raise ValueError("Response contains no output text")
    return "".join(chunks)


def generate(lesson, key, model):
    prompt = (
        "Tạo đúng 20 cặp câu Việt-Anh cho bài học tiếng Anh sau. "
        "Mỗi câu phải bám sát mục tiêu bài, là câu tự nhiên có thể dùng trong đời thực, "
        "và khác nội dung với 19 câu còn lại. Tăng dần độ khó trong phạm vi cấp độ. "
        "Bản dịch phải đúng nghĩa và tự nhiên. Giải thích bằng tiếng Việt vì sao câu tiếng Anh "
        "dùng từ, cấu trúc hoặc thì như vậy; chỉ nêu quy tắc thực sự áp dụng cho câu, "
        "không đưa giải thích chung chung. Với C1-C2, thể hiện sắc thái và lập luận phù hợp. "
        "Không tạo câu chỉ nói về việc học bài này. "
        f"Cấp độ: {lesson['level']}. Chủ đề: {lesson['topic']}. "
        f"Bài {lesson['lessonNumber']}/15: {lesson['title']}."
    )
    schema = {
        "type": "object",
        "properties": {
            "sentences": {
                "type": "array",
                "items": {
                    "type": "object",
                    "properties": {key: {"type": "string"} for key in ("vi", "en", "explanation")},
                    "required": ["vi", "en", "explanation"],
                    "additionalProperties": False,
                },
            }
        },
        "required": ["sentences"],
        "additionalProperties": False,
    }
    payload = {
        "model": model,
        "instructions": "Bạn là biên tập viên giáo trình tiếng Anh cho người Việt. Chỉ trả về JSON theo schema.",
        "input": prompt,
        "text": {"format": {"type": "json_schema", "name": "lesson_sentences", "strict": True, "schema": schema}},
        "max_output_tokens": 8000,
    }
    request = Request(
        API_URL,
        data=json.dumps(payload, ensure_ascii=False).encode("utf-8"),
        headers={"Authorization": f"Bearer {key}", "Content-Type": "application/json"},
        method="POST",
    )
    with urlopen(request, timeout=180) as result:
        response = json.load(result)
    return validate(json.loads(extract_text(response)), lesson)


def existing_valid(path, lesson):
    if not path.exists():
        return False
    try:
        data = json.loads(path.read_text(encoding="utf-8"))
        validate(data, lesson)
        return data.get("id") == lesson["id"]
    except (ValueError, KeyError, TypeError):
        return False


def main():
    parser = argparse.ArgumentParser()
    parser.add_argument("--dry-run", action="store_true")
    parser.add_argument("--limit", type=int, default=0, help="Maximum new lessons to generate; 0 means all")
    parser.add_argument("--model", default=os.getenv("LESSON_MODEL", "gpt-5.6-luna"))
    args = parser.parse_args()
    lessons = load_catalog()
    if args.dry_run:
        print(f"Catalog: {len(lessons)} lessons; output: {OUTPUT}")
        return
    key = os.getenv("OPENAI_API_KEY")
    if not key:
        raise SystemExit("OPENAI_API_KEY is required; no requests were sent")
    created = 0
    for lesson in lessons:
        path = OUTPUT / lesson["level"].lower() / f"{lesson['id']}.json"
        if existing_valid(path, lesson):
            continue
        for attempt in range(1, 6):
            try:
                data = generate(lesson, key, args.model)
                path.parent.mkdir(parents=True, exist_ok=True)
                temporary = path.with_suffix(".json.tmp")
                temporary.write_text(json.dumps(data, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")
                temporary.replace(path)
                print(f"{created + 1}: {lesson['id']} {lesson['title']}", flush=True)
                created += 1
                break
            except (HTTPError, URLError, ValueError, TimeoutError) as error:
                if isinstance(error, HTTPError) and error.code in (401, 403, 402):
                    raise SystemExit(f"API access failed ({error.code}); stopping without retry")
                if attempt == 5:
                    raise SystemExit(f"Failed on {lesson['id']} after five attempts: {error}")
                time.sleep(min(2 ** attempt, 30))
        if args.limit and created >= args.limit:
            break
    print(f"Created {created} lessons; existing valid files were skipped")


if __name__ == "__main__":
    main()
