#!/usr/bin/env python3
"""glossary — глоссарий терминов и сокращений по тексту.

Использование:
    python3 glossary.py --text doc.md
    python3 glossary.py --text doc.md --terms terms.txt --out glossary.md
    python3 glossary.py --text doc.md --min-count 2
    python3 glossary.py --demo

Что делает:
  1) Находит аббревиатуры (слова из 2+ заглавных подряд: ДДУ, ЖК, ИФА).
  2) Добавляет термины из внешнего списка (--terms, по одному в строке).
  3) Считает частоту каждого термина по всему тексту.
  4) Ищет явные определения: «X — это …», «X: …», «X (англ. …)».
  5) Печатает глоссарий: термин, частота, определение, контекст первого
     употребления. Термины без определения помечает.
  6) При --out пишет Markdown-глоссарий.
  Код выхода: 0 — успех, 2 — есть термины без определения, 1 — ошибка ввода.
"""
from __future__ import annotations

import argparse
import json
import re
import sys
from pathlib import Path

ABBR_RE = re.compile(r"\b[А-ЯЁA-Z]{2,6}\b")
TOKEN_RE = re.compile(r"[A-Za-zА-Яа-яЁё][A-Za-zА-Яа-яЁё\-]{2,}")
DEF_PATTERNS = [
    re.compile(r"^(?P<t>[A-Za-zА-ЯЁё][\w\- ]{1,40}?)\s*[—–-]\s*(?P<d>.{5,200})$", re.M),
    re.compile(r"^(?P<t>[A-Za-zА-ЯЁё][\w\- ]{1,40}?)\s*:\s*(?P<d>.{5,200})$", re.M),
    re.compile(r"^(?P<t>[A-Za-zА-ЯЁё][\w\- ]{1,40}?)\s*\(.*?\)\s*[—–-]\s*(?P<d>.{5,200})$", re.M),
]
CONTEXT_CHARS = 110


def normalize_term(term: str) -> str:
    return term.strip().strip(".,;:!?()[]{}\"'«»").strip()


def find_abbreviations(text: str) -> list[str]:
    out: list[str] = []
    for m in ABBR_RE.finditer(text):
        t = m.group(0)
        if t not in out:
            out.append(t)
    return out


def load_terms(path: str | None) -> list[str]:
    if not path:
        return []
    p = Path(path).expanduser()
    if not p.is_file():
        raise FileNotFoundError(f"Файл списка терминов не найден: {p}")
    terms: list[str] = []
    for line in p.read_text(encoding="utf-8", errors="ignore").splitlines():
        line = line.split("#", 1)[0].strip()
        if not line:
            continue
        t = normalize_term(line)
        if t and t not in terms:
            terms.append(t)
    return terms


def count_term(text: str, term: str) -> int:
    pattern = re.compile(r"(?<!\w)" + re.escape(term) + r"(?!\w)", re.I)
    return len(pattern.findall(text))


def find_definition(text: str, term: str) -> str | None:
    for pat in DEF_PATTERNS:
        for m in pat.finditer(text):
            t = normalize_term(m.group("t"))
            if t.lower() == term.lower():
                return m.group("d").strip()
    # определение в середине текста: «Термин — это ...»
    m = re.search(re.escape(term) + r"\s*[—–-]\s*(это|означает|то есть|расшифровка)\s+(.{5,200})",
                  text, re.I)
    if m:
        return m.group(2).strip()
    # «Термин: определение» в середине строки
    m = re.search(re.escape(term) + r"\s*:\s*(.{5,200})", text, re.I)
    if m:
        return m.group(1).strip()
    # «Термин (something) — определение»
    m = re.search(re.escape(term) + r"\s*\([^)]*\)\s*[—–-]\s*(.{5,200})", text, re.I)
    if m:
        return m.group(1).strip()
    return None


def first_context(text: str, term: str) -> str:
    m = re.search(r"(?<!\w)" + re.escape(term) + r"(?!\w)", text, re.I)
    if not m:
        return ""
    start = max(0, m.start() - CONTEXT_CHARS // 2)
    end = min(len(text), m.end() + CONTEXT_CHARS // 2)
    frag = text[start:end].replace("\n", " ").strip()
    return ("…" if start > 0 else "") + frag + ("…" if end < len(text) else "")


def build(text: str, extra_terms: list[str], min_count: int) -> dict:
    terms = find_abbreviations(text)
    for t in extra_terms:
        if t not in terms:
            terms.append(t)
    rows: list[dict] = []
    for t in terms:
        cnt = count_term(text, t)
        if cnt < min_count:
            continue
        definition = find_definition(text, t)
        rows.append({
            "term": t,
            "count": cnt,
            "definition": definition or "",
            "context": first_context(text, t),
            "has_definition": bool(definition),
        })
    rows.sort(key=lambda r: (-r["count"], r["term"]))
    missing = [r["term"] for r in rows if not r["has_definition"]]
    return {"terms": rows, "missing": missing, "total": len(rows),
            "ok": not missing}


def render(res: dict) -> str:
    out = ["# Глоссарий", ""]
    if not res["terms"]:
        out.append("Термины не найдены.")
        out.append("")
        return "\n".join(out)
    out.append(f"Терминов: {res['total']}, без определения: {len(res['missing'])}.")
    out.append("")
    out.append("| Термин | Частота | Определение |")
    out.append("|---|---|---|")
    for r in res["terms"]:
        d = r["definition"] if r["has_definition"] else "— не определён —"
        out.append(f"| {r['term']} | {r['count']} | {d} |")
    out.append("")
    out.append("## Контекст первого употребления")
    out.append("")
    for r in res["terms"]:
        out.append(f"- **{r['term']}** — {r['context']}")
    out.append("")
    if res["missing"]:
        out.append("## Нужно расшифровать")
        out.append("")
        for t in res["missing"]:
            out.append(f"- {t}")
        out.append("")
    return "\n".join(out)


DEMO_TEXT = """Объект: ЖК «Крокус», корпус 2.
ДДУ — договор долевого участия.
Площадь по ДДУ составляет 46,9 м2.
Отделка: чистовая. ИФА: ипотека с аннуитетом.
Цена по ДДУ: 8 900 000 ₽. Материнский капитал: 630 000 ₽.
"""


def _self_test() -> int:
    checks: list[tuple[str, bool]] = []

    def check(name, cond):
        checks.append((name, bool(cond)))

    abbr = find_abbreviations(DEMO_TEXT)
    check("аббревиатуры найдены", "ДДУ" in abbr and "ЖК" in abbr)
    check("слова в обычном регистре не аббревиатуры", "Объект" not in abbr)

    check("частота посчитана", count_term(DEMO_TEXT, "ДДУ") == 3)
    check("регистр не важен", count_term(DEMO_TEXT, "дду") == 3)

    d = find_definition(DEMO_TEXT, "ДДУ")
    check("определение найдено", d is not None and "договор" in d.lower())
    check("определение ИФА найдено", find_definition(DEMO_TEXT, "ИФА") is not None)

    res = build(DEMO_TEXT, [], 1)
    check("глоссарий собран", res["total"] >= 3)
    check("есть термины без определения", len(res["missing"]) > 0)
    check("вердикт не ок", res["ok"] is False)
    check("контекст не пустой", all(r["context"] for r in res["terms"]))

    extra = build(DEMO_TEXT, ["Отделка"], 1)
    check("внешний термин добавлен", any(r["term"] == "Отделка" for r in extra["terms"]))

    filtered = build(DEMO_TEXT, [], 5)
    check("фильтр по частоте работает", filtered["total"] < res["total"])

    check("рендер работает", "Глоссарий" in render(res))
    check("json сериализуется", isinstance(json.dumps(res, ensure_ascii=False), str))
    check("пустой текст не падает", build("", [], 1)["total"] == 0)
    check("нормализация термина", normalize_term("  ДДУ.  ") == "ДДУ")

    ok = all(c[1] for c in checks)
    for name, r in checks:
        if not r:
            print(f"FAIL: {name}")
    print(f"PASS {sum(1 for c in checks if c[1])}/{len(checks)}")
    return 0 if ok else 1


def main(argv=None) -> int:
    ap = argparse.ArgumentParser(description="glossary — глоссарий терминов по тексту")
    ap.add_argument("--text", help="файл с исходным текстом")
    ap.add_argument("--terms", help="файл со списком терминов (по одному в строке)")
    ap.add_argument("--min-count", type=int, default=1, help="минимальная частота термина")
    ap.add_argument("--out", help="файл для Markdown-глоссария")
    ap.add_argument("--json", action="store_true", help="вывести JSON")
    ap.add_argument("--demo", action="store_true", help="демонстрационный прогон")
    args = ap.parse_args(argv)

    if args.demo:
        text = DEMO_TEXT
        extra: list[str] = []
    else:
        if not args.text:
            ap.print_help()
            return 1
        p = Path(args.text).expanduser()
        if not p.is_file():
            print(f"Файл не найден: {p}", file=sys.stderr)
            return 1
        text = p.read_text(encoding="utf-8", errors="ignore")
        try:
            extra = load_terms(args.terms)
        except FileNotFoundError as exc:
            print(str(exc), file=sys.stderr)
            return 1

    res = build(text, extra, args.min_count)
    if args.json:
        print(json.dumps(res, ensure_ascii=False, indent=2))
    else:
        print(render(res))
    if args.out:
        op = Path(args.out).expanduser()
        op.parent.mkdir(parents=True, exist_ok=True)
        op.write_text(render(res), encoding="utf-8")
        print(f"Глоссарий записан: {op}")

    if args.demo:
        return 0
    return 0 if res["ok"] else 2


if __name__ == "__main__":
    if len(sys.argv) > 1 and sys.argv[1] == "--self-test":
        sys.exit(_self_test())
    sys.exit(main())
