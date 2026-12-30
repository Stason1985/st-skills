#!/usr/bin/env python3
"""Поиск непереведённых английских фраз в русских файлах навыков.

Инструмент офлайн: он ищет в SKILL.md навыков английские вставки
(слова-англицизмы и смешанные русско-английские строки) и по запросу
готовит заготовку SKILL.en.md с отмеченными местами.
"""
from __future__ import annotations

import argparse
import json
import re
import os
import sys
from pathlib import Path

sys.dont_write_bytecode = True
sys.path.insert(0, str(Path(__file__).resolve().parent))
import _stkit as kit  # noqa: E402

# частые англицизмы, которые обычно остаются непереведёнными
ANGLICISMS = (
    "api", "yaml", "json", "csv", "html", "http", "https", "url", "demo", "eval",
    "snippet", "webhook", "landing page", "dashboard", "ai", "ml", "llm", "saas",
    "prompt", "skill", "workflow", "deploy", "release", "commit", "readme",
    "license", "checklist", "best practice", "fallback", "timeout", "token",
    "output", "input", "template", "parser", "render", "build", "setup",
)

LATIN_RX = re.compile(r"[A-Za-z][A-Za-z\-]{2,}")
CYR_RX = re.compile(r"[А-Яа-яЁё]")
PHRASE_RX = re.compile(r"[A-Za-z][A-Za-z\-]*(?:[ ]+[A-Za-z][A-Za-z\-]*)*")


def strip_code(text: str) -> str:
    """Убрать блоки кода и inline-код, чтобы не ловить служебные строки."""
    out = []
    in_fence = False
    for line in (text or "").splitlines():
        if line.strip().startswith("```"):
            in_fence = not in_fence
            out.append("")
            continue
        if in_fence:
            out.append("")
            continue
        out.append(re.sub(r"`[^`]*`", "", line))
    return "\n".join(out)


def find_in_text(text: str) -> list[dict]:
    """Найти английские фразы в тексте навыка."""
    hits: list[dict] = []
    for num, line in enumerate(strip_code(text).splitlines(), 1):
        if not CYR_RX.search(line):
            # строка целиком английская — это нормальный английский текст
            continue
        phrases: list[str] = []
        for word in ANGLICISMS:
            rx = re.compile(r"(?i)(?<![A-Za-z])" + re.escape(word) + r"(?![A-Za-z])")
            for m in rx.finditer(line):
                phrases.append(m.group(0))
        for phrase in dict.fromkeys(phrases):
            hits.append({"line": num, "phrase": phrase, "text": line.strip()[:120]})
    return hits


def scan_skills(root: Path | None = None) -> dict[str, list[dict]]:
    """Просканировать SKILL.md всех навыков."""
    out: dict[str, list[dict]] = {}
    for d in kit.skill_dirs(root):
        path = d / "SKILL.md"
        hits = find_in_text(kit.read_text(path))
        if hits:
            out[d.name] = hits
    return out


def draft(slug: str, hits: list[dict]) -> str:
    """Собрать заготовку SKILL.en.md с отмеченными местами."""
    lines = [
        "---",
        "name: " + slug,
        "description: TODO: перевести описание навыка на английский",
        "license: MIT",
        "---",
        "",
        "# " + slug,
        "",
        "TODO: перевести этот навык на английский язык.",
        "",
        "## Непереведённые фразы (найдено автоматически)",
        "",
    ]
    if not hits:
        lines.append("- непереведённых фраз не найдено")
    else:
        for h in hits:
            lines.append(f"- строка {h['line']}: `{h['phrase']}` — {h['text']}")
    lines += ["", "## Demo", "", "TODO: привести пример на английском.", ""]
    return "\n".join(lines)


def demo() -> int:
    """Показать пример работы."""
    print("=== demo: i18n-localizer ===")
    sample = (
        "Этот навык работает с API и читает JSON.\n"
        "Смотрите раздел Demo в README.\n"
        "```\napi_key = 123\n```\n"
    )
    hits = find_in_text(sample)
    print(f"находок в образце: {len(hits)}")
    for h in hits:
        print(f"  строка {h['line']}: {h['phrase']}")
    found = scan_skills()
    print(f"навыков с английскими вставками: {len(found)}")
    return 0


def self_test() -> int:
    """Самопроверка инструмента."""
    mixed = find_in_text("Работает с API и читает JSON файлы")
    assert mixed, "смешанная строка не найдена"
    assert any("api" in h["phrase"].lower() for h in mixed), "англицизм не распознан"
    pure = find_in_text("This skill works with API and JSON files")
    assert not pure, "чисто английская строка засчитана"
    code = find_in_text("```\napi_key = 1\n```")
    assert not code, "блок кода не пропущен"
    inline = find_in_text("смотри `api_key` в примере")
    assert not inline, "inline-код не пропущен"
    assert find_in_text("") == []
    hits_ok = "## Непереведённые фразы" in draft("demo-skill", mixed)
    assert hits_ok, "заготовка не содержит раздел находок"
    empty_ok = "непереведённых фраз не найдено" in draft("demo-skill", [])
    assert empty_ok, "заготовка для чистого навыка неверна"
    assert draft("demo-skill", []).startswith("---"), "заготовка без frontmatter"
    checks = [
        ("смешанная строка найдена", lambda: bool(mixed)),
        ("англицизм распознан", lambda: any("api" in h["phrase"].lower() for h in mixed)),
        ("чистый английский пропущен", lambda: not pure),
        ("блок кода пропущен", lambda: not code),
        ("inline-код пропущен", lambda: not inline),
        ("пустой текст без находок", lambda: find_in_text("") == []),
        ("заготовка содержит раздел", lambda: hits_ok),
        ("заготовка для чистого навыка", lambda: empty_ok),
        ("заготовка с frontmatter", lambda: draft("demo-skill", []).startswith("---")),
        ("скан репозитория отрабатывает", lambda: isinstance(scan_skills(), dict)),
        ("фраза сохраняет номер строки", lambda: all(h["line"] >= 1 for h in mixed)),
    ]
    return kit.run_self_test(checks)


def main() -> int:
    parser = argparse.ArgumentParser(
        description="Поиск непереведённых английских фраз в русских файлах навыков.")
    parser.add_argument("--slug", help="проверить только один навык")
    parser.add_argument("--write", action="store_true", help="сохранить заготовки в dist/i18n")
    parser.add_argument("--demo", action="store_true", help="быстрый пример работы")
    parser.add_argument("--self-test", action="store_true", help="самопроверка инструмента")
    parser.add_argument("--json", action="store_true", help="вывести результат в JSON")
    args = parser.parse_args()

    if args.self_test:
        return self_test()
    if args.demo:
        return demo()

    found = scan_skills()
    if args.slug:
        found = {k: v for k, v in found.items() if k == args.slug}
    total = sum(len(v) for v in found.values())

    if args.json:
        print(json.dumps({"skills": len(found), "hits": total, "found": found},
                         ensure_ascii=False, indent=2))
    else:
        print(f"i18n-localizer: навыков с английскими вставками: {len(found)}, находок: {total}")
        for slug, hits in list(found.items())[:20]:
            print(f"  {slug}:")
            for h in hits[:5]:
                print(f"    строка {h['line']}: {h['phrase']}")
        if len(found) > 20:
            print(f"  ... ещё {len(found) - 20} навыков")

    if args.write and found:
        out_dir = kit.ROOT / "dist" / "i18n"
        out_dir.mkdir(parents=True, exist_ok=True)
        for slug, hits in found.items():
            path = out_dir / f"{slug}.SKILL.en.md"
            path.write_text(draft(slug, hits), encoding="utf-8")
        print(f"заготовки записаны в {out_dir}")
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
