#!/usr/bin/env python3
"""quote-card — разметка карточки с цитатой.

Считает перенос строк под заданную ширину, подбирает кегль, проверяет контраст
палитры и отдаёт JSON-макет для рендера.

Использование:
    python3 quote_card.py --text quote.txt --width 40 --font-size 48
    python3 quote_card.py --text quote.txt --json --out card.json
    python3 quote_card.py --demo
    python3 quote_card.py --self-test
"""
from __future__ import annotations

import argparse
import json
import re
import sys
from pathlib import Path

PALETTES = {
    "light": {"bg": "#FFFFFF", "fg": "#111111", "accent": "#F2C200"},
    "dark": {"bg": "#0B1220", "fg": "#F5F7FA", "accent": "#F2C200"},
    "yellow": {"bg": "#F2C200", "fg": "#0B1220", "accent": "#0B1220"},
}


def wrap(text: str, width: int) -> list[str]:
    words = text.split()
    if not words:
        return []
    lines, cur = [], words[0]
    for w in words[1:]:
        if len(cur) + 1 + len(w) <= width:
            cur += " " + w
        else:
            lines.append(cur)
            cur = w
    lines.append(cur)
    return lines


def fit_font_size(lines: list[str], width: int, max_lines: int, base: int) -> int:
    size = base
    while size > 12 and (len(lines) > max_lines or any(len(l) > width for l in lines)):
        size -= 2
    return size


def contrast_ratio(fg: str, bg: str) -> float:
    def lum(hex_color: str) -> float:
        h = hex_color.lstrip("#")
        r, g, b = (int(h[i:i + 2], 16) / 255 for i in (0, 2, 4))

        def c(v):
            return v / 12.92 if v <= 0.03928 else ((v + 0.055) / 1.055) ** 2.4

        return 0.2126 * c(r) + 0.7152 * c(g) + 0.0722 * c(b)

    l1, l2 = lum(fg), lum(bg)
    if l1 < l2:
        l1, l2 = l2, l1
    return round((l1 + 0.05) / (l2 + 0.05), 2)


def layout(text: str, width: int, font_size: int, max_lines: int, palette: str) -> dict:
    lines = wrap(text, width)
    fitted = fit_font_size(lines, width, max_lines, font_size)
    pal = PALETTES.get(palette, PALETTES["dark"])
    ratio = contrast_ratio(pal["fg"], pal["bg"])
    return {
        "text": text,
        "lines": lines,
        "line_count": len(lines),
        "width_chars": width,
        "font_size": fitted,
        "requested_font_size": font_size,
        "max_lines": max_lines,
        "palette": palette,
        "colors": pal,
        "contrast_ratio": ratio,
        "contrast_ok": ratio >= 4.5,
        "height_estimate_px": len(lines) * round(fitted * 1.3),
        "author_slot": True,
    }


def render(card: dict) -> str:
    lines = ["# Карточка цитаты", "",
             f"Палитра: {card['palette']} (фон {card['colors']['bg']}, текст {card['colors']['fg']})",
             f"Контраст: {card['contrast_ratio']}:1 — "
             f"{'норма' if card['contrast_ok'] else 'ниже нормы WCAG AA'}",
             f"Кегль: {card['font_size']} (запрошено {card['requested_font_size']}), "
             f"строк: {card['line_count']} из {card['max_lines']}", "",
             "## Разбивка", ""]
    lines += [f"{i}. {l}" for i, l in enumerate(card["lines"], 1)]
    lines += ["", "## JSON-макет", "",
              json.dumps(card, ensure_ascii=False, indent=2)]
    return "\n".join(lines)


DEMO = """Квартира с видом на город — это не про площадь, а про перспективу,
которую вы будете видеть каждое утро."""


def self_test() -> int:
    checks: list[tuple[str, bool]] = []

    def chk(name, cond):
        checks.append((name, bool(cond)))

    lines = wrap("один два три четыре пять", 9)
    chk("перенос по ширине", all(len(l) <= 9 for l in lines))
    chk("слов не потеряно", sum(len(l.split()) for l in lines) == 5)
    chk("пустой текст", wrap("", 10) == [])
    card = layout(DEMO, 40, 48, 6, "dark")
    chk("строки посчитаны", card["line_count"] >= 1)
    chk("кегль в диапазоне", 12 <= card["font_size"] <= 48)
    chk("контраст посчитан", card["contrast_ratio"] > 1)
    chk("тёмная палитра проходит", card["contrast_ok"] is True)
    chk("высота оценена", card["height_estimate_px"] > 0)
    chk("рендер — текст", "Карточка цитаты" in render(card))
    chk("json сериализуется", isinstance(json.dumps(card, ensure_ascii=False), str))
    chk("жёлтая палитра читаема", layout("тест", 40, 48, 6, "yellow")["contrast_ok"])
    chk("кегль уменьшается при длинном тексте",
        layout("word " * 60, 30, 48, 4, "dark")["font_size"] < 48)
    chk("слот автора есть", card["author_slot"] is True)
    ok = all(c[1] for c in checks)
    for name, r in checks:
        print(("PASS " if r else "FAIL ") + name)
    print(f"{'PASS' if ok else 'FAIL'} {sum(c[1] for c in checks)}/{len(checks)}")
    return 0 if ok else 1


def main(argv=None) -> int:
    ap = argparse.ArgumentParser(description="quote-card — макет карточки с цитатой")
    ap.add_argument("--text", help="файл с текстом цитаты")
    ap.add_argument("--width", type=int, default=40, help="ширина в символах")
    ap.add_argument("--font-size", type=int, default=48, help="кегль в px")
    ap.add_argument("--max-lines", type=int, default=6, help="максимум строк")
    ap.add_argument("--palette", choices=list(PALETTES), default="dark", help="палитра карточки")
    ap.add_argument("--author", help="подпись автора")
    ap.add_argument("--out", help="файл для JSON-макета")
    ap.add_argument("--json", action="store_true")
    ap.add_argument("--demo", action="store_true")
    ap.add_argument("--self-test", action="store_true")
    args = ap.parse_args(argv)

    if args.self_test:
        return self_test()
    if args.demo:
        text = DEMO
    else:
        if not args.text:
            ap.print_help()
            return 1
        p = Path(args.text).expanduser()
        if not p.is_file():
            print(f"Файл не найден: {p}", file=sys.stderr)
            return 1
        text = p.read_text(encoding="utf-8", errors="ignore")

    card = layout(text, args.width, args.font_size, args.max_lines, args.palette)
    card["author"] = args.author or ""
    if args.json:
        print(json.dumps(card, ensure_ascii=False, indent=2))
    else:
        print(render(card))
    if args.out:
        op = Path(args.out).expanduser()
        op.parent.mkdir(parents=True, exist_ok=True)
        op.write_text(json.dumps(card, ensure_ascii=False, indent=2), encoding="utf-8")
        print(f"Макет записан: {op}")
    return 0


if __name__ == "__main__":
    sys.exit(main())
