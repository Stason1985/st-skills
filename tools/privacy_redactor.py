#!/usr/bin/env python3
"""Маскирование персональных данных в тексте.

Инструмент работает офлайн и ничего не отправляет: он заменяет email,
телефоны, ИНН, СНИЛС, номера карт и имена (по ключам name/имя/client/клиент)
на маски и печатает отчёт о том, что именно замаскировано.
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

# (тип данных, регулярное выражение, маска)
RULES: list[tuple[str, str, str]] = [
    ("email", r"[A-Za-z0-9._%+\-]+@[A-Za-z0-9.\-]+\.[A-Za-z]{2,}", "[email]"),
    ("снилс", r"\b\d{3}-\d{3}-\d{3}[ -]?\d{2}\b", "[снилс]"),
    ("инн", r"\b\d{10,12}\b", "[инн]"),
    ("карта", r"\b(?:\d[ -]?){13,19}\b", "[карта]"),
    ("телефон", r"(?:\+7|8)[\s\-()]*\d{3}[\s\-()]*\d{3}[\s\-()]*\d{2}[\s\-()]*\d{2}", "[телефон]"),
]

# ключи, значение которых считается именем
NAME_KEYS = ("name", "имя", "client", "клиент", "client_name", "имя_клиента", "получатель")
NAME_RX = re.compile(
    r"(?i)([\"']?\b(?:" + "|".join(NAME_KEYS) + r")\b[\"']?\s*[:=]\s*[\"']?)([^\s,;\"'}]+)"
)


def redact(text: str) -> tuple[str, dict]:
    """Замаскировать персональные данные, вернуть (текст, счётчики)."""
    counts: dict[str, int] = {}
    out = text or ""

    def repl_name(m):
        counts["имя"] = counts.get("имя", 0) + 1
        return m.group(1) + "[имя]"

    out = NAME_RX.sub(repl_name, out)

    for kind, pattern, mask in RULES:
        def repl(m, kind=kind, mask=mask):
            counts[kind] = counts.get(kind, 0) + 1
            return mask
        out = re.sub(pattern, repl, out)

    return out, counts


def report(text: str, source: str, show: bool = True) -> tuple[str, dict]:
    """Замаскировать текст и напечатать отчёт."""
    masked, counts = redact(text)
    print(f"privacy-redactor: источник {source}")
    if not counts:
        print("персональные данные не найдены")
    else:
        print("замаскировано:")
        for kind, n in sorted(counts.items()):
            print(f"  {kind}: {n}")
    if show:
        print("---")
        print(masked)
        print("---")
    return masked, counts


def demo() -> int:
    """Показать пример работы."""
    print("=== demo: privacy-redactor ===")
    sample = (
        'Клиент: client="Иван Петров", email ivan.petrov@example.com, '
        "телефон +7 (999) 123-45-67, ИНН 7707083893, карта 4276 3800 1234 5678\n"
    )
    masked, counts = report(sample, "demo")
    print(f"итого типов: {len(counts)}")
    return 0


def self_test() -> int:
    """Самопроверка инструмента."""
    email = redact("почта ivan@example.com тут")
    assert "[email]" in email[0], "email не замаскирован"
    phone = redact("звоните +7 999 123 45 67")
    assert "[телефон]" in phone[0], "телефон не замаскирован"
    inn = redact("ИНН 7707083893")
    assert "[инн]" in inn[0], "ИНН не замаскирован"
    card = redact("карта 4276380012345678")
    assert "[карта]" in card[0], "карта не замаскирована"
    snils = redact("СНИЛС 123-456-789 00")
    assert "[снилс]" in snils[0], "СНИЛС не замаскирован"
    named = redact('name="Иван Петров"')
    assert "[имя]" in named[0], "имя по ключу name не замаскировано"
    named_ru = redact('имя: Пётр')
    assert "[имя]" in named_ru[0], "имя по ключу имя не замаскировано"
    clean = redact("обычный текст без персональных данных")
    assert not clean[1], "чистый текст дал маски"
    assert redact("")[1] == {}, "пустой текст дал маски"
    assert sum(redact("a@b.ru и c@d.ru")[1].values()) == 2, "счётчик email неверен"
    checks = [
        ("email маскируется", lambda: "[email]" in email[0]),
        ("телефон маскируется", lambda: "[телефон]" in phone[0]),
        ("ИНН маскируется", lambda: "[инн]" in inn[0]),
        ("карта маскируется", lambda: "[карта]" in card[0]),
        ("СНИЛС маскируется", lambda: "[снилс]" in snils[0]),
        ("имя по ключу name", lambda: "[имя]" in named[0]),
        ("имя по ключу имя", lambda: "[имя]" in named_ru[0]),
        ("чистый текст без масок", lambda: not clean[1]),
        ("пустой текст без масок", lambda: not redact("")[1]),
        ("счётчик совпадает", lambda: sum(redact("a@b.ru и c@d.ru")[1].values()) == 2),
        ("исходный текст не меняется", lambda: redact("a@b.ru")[0] != "a@b.ru"),
        ("отчёт печатается", lambda: report("a@b.ru", "self-test", show=False)[1].get("email") == 1),
    ]
    return kit.run_self_test(checks)


def load_input(args) -> str:
    """Взять текст из --text, --file или stdin."""
    if args.text:
        return args.text
    if args.file:
        return kit.read_text(args.file)
    if not sys.stdin.isatty():
        return sys.stdin.read()
    return ""


def main() -> int:
    parser = argparse.ArgumentParser(
        description="Маскирование персональных данных в тексте (offline, без сети).")
    parser.add_argument("--file", help="файл для обработки")
    parser.add_argument("--text", help="текст для обработки")
    parser.add_argument("--no-show", action="store_true", help="не печатать замаскированный текст")
    parser.add_argument("--demo", action="store_true", help="быстрый пример работы")
    parser.add_argument("--self-test", action="store_true", help="самопроверка инструмента")
    parser.add_argument("--json", action="store_true", help="вывести отчёт в JSON")
    args = parser.parse_args()

    if args.self_test:
        return self_test()
    if args.demo:
        return demo()

    text = load_input(args)
    if not text.strip():
        print("нечего обрабатывать: пустой текст (задайте --file, --text или подайте stdin)")
        return 0
    masked, counts = redact(text)
    if args.json:
        print(json.dumps({"counts": counts, "masked": masked}, ensure_ascii=False, indent=2))
        return 0
    report(text, str(args.file or ("--text" if args.text else "stdin")), show=not args.no_show)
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
