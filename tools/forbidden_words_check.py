#!/usr/bin/env python3
"""forbidden-words-check — регресс против запрещённых слов в публичных текстах.

Правило Стаса: в публичных текстах нельзя упоминать «AI», «ИИ»,
«нейросеть»/«нейросети». Проверка идёт по всем публичным текстам
репозитория S.T. Skills и по собранным артефактам лендинга
(landing/.well-known), чтобы запрещённое слово не уехало в публикацию.

Что сканируется:
  * skills/<slug>/SKILL.md, SKILL.en.md, README.md, README.en.md;
  * skills/<slug>/examples/** и skills/<slug>/references/**;
  * README.md, README.en.md, AGENTS.md, CHANGELOG.md, SECURITY.md, docs/*.md;
  * landing/.well-known/** (текстовые файлы, если каталог есть рядом).

Что НЕ сканируется: исходный код (scripts/, adapter.py), манифесты и
технические идентификаторы (ai-catalog.json, glama.ai, npm-пакеты) —
они служебные, а не публичные тексты.

Только стандартная библиотека, без сети.
"""
from __future__ import annotations

import argparse
import json
import re
import sys
from pathlib import Path

sys.dont_write_bytecode = True
sys.path.insert(0, str(Path(__file__).resolve().parent))
from _stkit import (  # noqa: E402
    add_common_args,
    read_text,
    run_self_test,
    skill_dirs,
)

# Запрещённые слова.
#   AI   — латинское слово целиком, регистр значим (технические ai-catalog.json не ловим);
#   ИИ   — кириллица заглавными, целиком (иначе ловим «рекомендации»);
#   нейросет* — в любом регистре и в любом падеже.
PATTERNS = (
    ("AI", re.compile(r"\bAI\b")),
    ("ИИ", re.compile(r"\bИИ\b")),
    ("нейросет", re.compile(r"нейросет", re.IGNORECASE)),
)

# Технические имена, которые не считаем публичным упоминанием.
ALLOWLIST = (
    "ai-catalog.json",
    "glama.ai",
    "agentskills.io",
)

TEXT_SUFFIXES = (".md", ".txt", ".json", ".yaml", ".yml")

SKILL_FILE_NAMES = ("SKILL.md", "SKILL.en.md", "README.md", "README.en.md")
SKILL_DIRS = ("examples", "references")

ROOT_FILES = (
    "README.md",
    "README.en.md",
    "AGENTS.md",
    "CHANGELOG.md",
    "SECURITY.md",
    "AWOME-LIST-ENTRY.md",
)


def landing_dir(root: Path) -> Path | None:
    """Каталог landing/ рядом с репозиторием (если он есть)."""
    for candidate in (root.parent / "landing", root / "landing"):
        if candidate.is_dir():
            return candidate
    return None


def iter_public_files(root: Path) -> list[Path]:
    """Список публичных текстовых файлов репозитория и landing/.well-known."""
    files: list[Path] = []
    for name in ROOT_FILES:
        p = root / name
        if p.is_file():
            files.append(p)
    docs = root / "docs"
    if docs.is_dir():
        files.extend(sorted(q for q in docs.rglob("*") if q.is_file() and q.suffix in TEXT_SUFFIXES))
    for skill in skill_dirs(root):
        for name in SKILL_FILE_NAMES:
            p = skill / name
            if p.is_file():
                files.append(p)
        for sub in SKILL_DIRS:
            d = skill / sub
            if d.is_dir():
                files.extend(sorted(
                    q for q in d.rglob("*")
                    if q.is_file() and q.suffix in TEXT_SUFFIXES and "__pycache__" not in q.parts
                ))
    land = landing_dir(root)
    if land is not None:
        well = land / ".well-known"
        if well.is_dir():
            files.extend(sorted(
                q for q in well.rglob("*")
                if q.is_file() and q.suffix in TEXT_SUFFIXES and "__pycache__" not in q.parts
            ))
    # без дублей, в стабильном порядке
    seen: set[Path] = set()
    out: list[Path] = []
    for p in files:
        if p not in seen:
            seen.add(p)
            out.append(p)
    return out


def strip_allowed(text: str) -> str:
    """Убрать технические имена из проверяемого текста."""
    for token in ALLOWLIST:
        text = text.replace(token, "")
    return text


def find_forbidden(text: str) -> list[tuple[str, int, str]]:
    """Найти запрещённые слова: список (слово, номер строки, строка)."""
    out: list[tuple[str, int, str]] = []
    for lineno, line in enumerate(strip_allowed(text or "").splitlines(), 1):
        for word, pattern in PATTERNS:
            for m in pattern.finditer(line):
                out.append((word, lineno, line.strip()[:160]))
    return out


def scan(root: Path | None = None) -> dict:
    """Просканировать публичные тексты и вернуть отчёт."""
    base = Path(root) if root else Path(__file__).resolve().parents[1]
    files = iter_public_files(base)
    hits: list[dict] = []
    for path in files:
        text = read_text(path)
        if not text:
            continue
        for word, lineno, line in find_forbidden(text):
            hits.append({
                "word": word,
                "file": str(path),
                "line": lineno,
                "text": line,
            })
    return {
        "root": str(base),
        "files_scanned": len(files),
        "hits": hits,
        "ok": not hits,
    }


def print_report(report: dict) -> None:
    print(f"forbidden-words-check: файлов проверено — {report['files_scanned']}")
    if not report["hits"]:
        print("запрещённых слов не найдено")
        return
    for h in report["hits"]:
        try:
            rel = Path(h["file"]).relative_to(report["root"])
        except ValueError:
            rel = h["file"]
        print(f"  {rel}:{h['line']}: [{h['word']}] {h['text']}")
    print(f"Итог: найдено запрещённых слов — {len(report['hits'])}")


def demo() -> int:
    print("=== demo: forbidden-words-check ===")
    print("Проверяются публичные тексты: SKILL.md, README.md, examples/, references/, landing/.well-known")
    print("Запрещённые слова: AI, ИИ, нейросеть/нейросети")
    sample = "Чистит текст от AI-примет и делает его нейросетевым."
    for word, lineno, line in find_forbidden(sample):
        print(f"  пример срабатывания: {word} (строка {lineno}): {line}")
    report = scan()
    print(f"файлов проверено: {report['files_scanned']}, запрещённых слов: {len(report['hits'])}")
    return 0


def self_test() -> int:
    root = Path(__file__).resolve().parents[1]
    report = scan(root)
    files = iter_public_files(root)

    def found(text: str) -> bool:
        return bool(find_forbidden(text))

    checks = [
        ("репозиторий найден", lambda: root.exists()),
        ("навыки найдены", lambda: bool(skill_dirs(root))),
        ("список файлов непустой", lambda: len(files) > 0),
        ("ловец AI работает", lambda: found("скрипт AI-примет")),
        ("ловец ИИ работает", lambda: found("ИИ не знает, что это значит")),
        ("ловец нейросети работает", lambda: found("текст от нейросети")),
        ("ловец нейросеть работает", lambda: found("написано нейросетью")),
        ("чистый текст проходит", lambda: not found("обычный русский текст без запрещённых слов")),
        ("слова внутри слов не ловятся", lambda: not found("рекомендации и рецензии")),
        ("FAIL не считается AI", lambda: not found("FAIL: проверка не пройдена")),
        ("технические имена исключены", lambda: not found("каталог ai-catalog.json и glama.ai")),
        ("номер строки определяется", lambda: find_forbidden("чисто\nAI тут")[0][1] == 2),
        ("отчёт содержит files_scanned", lambda: isinstance(report.get("files_scanned"), int)),
        ("отчёт содержит hits", lambda: isinstance(report.get("hits"), list)),
        ("навыки проверяются", lambda: any("/skills/" in f for f in map(str, files))),
        ("examples проверяются", lambda: any("examples" in f for f in map(str, files))),
        ("references проверяются", lambda: any("references" in f for f in map(str, files))),
    ]
    return run_self_test(checks)


def main() -> int:
    parser = argparse.ArgumentParser(
        description="forbidden-words-check — проверка публичных текстов на запрещённые слова "
                    "(AI, ИИ, нейросеть/нейросети).")
    parser.add_argument("--root", help="корень репозитория (по умолчанию — родитель tools/)")
    add_common_args(parser)
    args = parser.parse_args()

    if args.demo:
        return demo()
    if args.self_test:
        return self_test()

    report = scan(Path(args.root) if args.root else None)
    if args.json:
        print(json.dumps(report, ensure_ascii=False, indent=2))
    else:
        print_report(report)
    return 0 if report["ok"] else 1


if __name__ == "__main__":
    sys.exit(main())
