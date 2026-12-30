#!/usr/bin/env python3
"""Сбор и классификация отзывов пользователей о навыках.

Отзыв принимается из --text или stdin, классифицируется по ключевым словам
(баг, пожелание, ошибка, другое), сохраняется в feedback/feedback.jsonl
и печатается сводка по типам.
"""
from __future__ import annotations

import argparse
import json
import re
import os
import sys
from datetime import datetime, timezone
from pathlib import Path

sys.dont_write_bytecode = True
sys.path.insert(0, str(Path(__file__).resolve().parent))
import _stkit as kit  # noqa: E402

TYPES = ("баг", "пожелание", "ошибка", "другое")

# (тип, ключевые слова)
KEYWORDS: dict[str, tuple[str, ...]] = {
    "ошибка": ("ошибка", "error", "exception", "трейс", "traceback", "500", "не открывается", "сломалось"),
    "баг": ("баг", "bug", "не работает", "не работает", "падает", "crash", "неверно", "неправильно", "вместо"),
    "пожелание": ("хочу", "добавь", "было бы", "нужна", "нужен", "feature", "запрос", "поддержка",
                  "пожалуйста", "идея", "предложение"),
}

LOOP_WORDS = ("спасибо", "круто", "отлично", "нравится", "полезно", "работает как надо")


def classify(text: str) -> tuple[str, str]:
    """Определить тип отзыва и пояснение."""
    low = (text or "").lower()
    for kind, words in KEYWORDS.items():
        for w in words:
            if w in low:
                return kind, f"совпадение по слову «{w}»"
    for w in LOOP_WORDS:
        if w in low:
            return "другое", f"положительный отзыв («{w}»)"
    return "другое", "нет ключевых слов"


def save(text: str, path: Path | None = None) -> dict:
    """Сохранить отзыв в JSONL и вернуть запись."""
    target = Path(path) if path else kit.FEEDBACK_PATH
    target.parent.mkdir(parents=True, exist_ok=True)
    kind, note = classify(text)
    record = {
        "at": datetime.now(timezone.utc).isoformat(timespec="seconds"),
        "type": kind,
        "note": note,
        "text": (text or "").strip(),
    }
    with target.open("a", encoding="utf-8") as fh:
        fh.write(json.dumps(record, ensure_ascii=False) + "\n")
    return record


def load_all(path: Path | None = None) -> list[dict]:
    """Прочитать все сохранённые отзывы."""
    target = Path(path) if path else kit.FEEDBACK_PATH
    if not target.exists():
        return []
    rows = []
    for line in target.read_text(encoding="utf-8").splitlines():
        line = line.strip()
        if not line:
            continue
        try:
            rows.append(json.loads(line))
        except json.JSONDecodeError:
            continue
    return rows


def summarize(rows: list[dict]) -> dict[str, int]:
    """Сводка по типам отзывов."""
    counts = {t: 0 for t in TYPES}
    for r in rows:
        counts[r.get("type", "другое")] = counts.get(r.get("type", "другое"), 0) + 1
    return counts


def demo() -> int:
    """Показать пример работы."""
    print("=== demo: feedback-collector ===")
    samples = [
        "Не работает экспорт, падает с ошибкой",
        "Хочу добавить поддержку PDF",
        "Спасибо, очень полезно",
        "Сегодня вторник",
    ]
    for s in samples:
        kind, note = classify(s)
        print(f"  [{kind}] {s} ({note})")
    return 0


def self_test() -> int:
    """Самопроверка инструмента."""
    import tempfile
    with tempfile.TemporaryDirectory() as tmp:
        path = Path(tmp) / "feedback.jsonl"
        rec = save("Навык падает, ошибка", path)
        assert rec["type"] == "ошибка", f"тип определён неверно: {rec['type']}"
        assert path.exists(), "файл отзывов не создан"
        created_ok = path.exists()
        rows = load_all(path)
        assert len(rows) == 1, "отзыв не сохранён"
        assert classify("добавьте, пожалуйста, поддержку PDF")[0] == "пожелание"
        assert classify("не работает кнопка")[0] == "баг"
        assert classify("просто заметка")[0] == "другое"
        counts = summarize(rows)
        assert counts["ошибка"] == 1, "сводка неверна"
        save("ещё один отзыв про баг", path)
        assert len(load_all(path)) == 2, "второй отзыв не сохранён"
        assert summarize(load_all(path))["баг"] == 1
        assert load_all(Path(tmp) / "нет.jsonl") == []
    checks = [
        ("ошибка определена", lambda: classify("ошибка при запуске")[0] == "ошибка"),
        ("баг определён", lambda: classify("не работает")[0] == "баг"),
        ("пожелание определено", lambda: classify("хочу добавить PDF")[0] == "пожелание"),
        ("другое определено", lambda: classify("сегодня вторник")[0] == "другое"),
        ("пояснение не пустое", lambda: bool(classify("баг")[1])),
        ("отзыв сохраняется", lambda: bool(rec)),
        ("файл создан", lambda: created_ok),
        ("сводка считается", lambda: sum(summarize(rows).values()) == 1),
        ("пустой журнал", lambda: load_all(Path("/tmp/нет-такого-файла.jsonl")) == []),
        ("тип из четырёх вариантов", lambda: classify("ошибка")[0] in TYPES),
        ("текст сохраняется в записи", lambda: rec["text"].startswith("Навык")),
        ("demo отрабатывает", lambda: demo() == 0),
    ]
    return kit.run_self_test(checks)


def main() -> int:
    parser = argparse.ArgumentParser(
        description="Сбор отзывов о навыках: классификация и журнал feedback/feedback.jsonl.")
    parser.add_argument("--text", help="текст отзыва")
    parser.add_argument("--path", help="путь к файлу журнала (по умолчанию feedback/feedback.jsonl)")
    parser.add_argument("--summary", action="store_true", help="только показать сводку по журналу")
    parser.add_argument("--demo", action="store_true", help="быстрый пример работы")
    parser.add_argument("--self-test", action="store_true", help="самопроверка инструмента")
    parser.add_argument("--json", action="store_true", help="вывести результат в JSON")
    args = parser.parse_args()

    if args.self_test:
        return self_test()
    if args.demo:
        return demo()

    path = Path(args.path) if args.path else kit.FEEDBACK_PATH
    if not args.summary:
        text = args.text or ("" if sys.stdin.isatty() else sys.stdin.read())
        if not text.strip():
            print("нечего сохранять: пустой отзыв (задайте --text или подайте stdin)")
            return 0
        record = save(text, path)
        if args.json:
            print(json.dumps(record, ensure_ascii=False, indent=2))
        else:
            print(f"отзыв сохранён: тип «{record['type']}» ({record['note']})")

    rows = load_all(path)
    counts = summarize(rows)
    if args.json:
        print(json.dumps({"total": len(rows), "counts": counts}, ensure_ascii=False, indent=2))
        return 0
    print(f"отзывов всего: {len(rows)}")
    for kind in TYPES:
        print(f"  {kind}: {counts.get(kind, 0)}")
    return 0


if __name__ == "__main__":
    try:
        raise SystemExit(main())
    except BrokenPipeError:
        # вывод прерван пайпом (head) — закрываем stdout, чтобы не было ошибки при flush
        try:
            os.dup2(os.open(os.devnull, os.O_WRONLY), sys.stdout.fileno())
        except Exception:
            pass
        raise SystemExit(0)
