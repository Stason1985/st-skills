#!/usr/bin/env python3
"""Проверка ссылок и источников без обращения к сети.

Инструмент вытаскивает URL из текста, проверяет их синтаксис, ищет дубли
и печатает таблицу «источник → статус → заметка». Сетевых запросов нет.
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

URL_RX = re.compile(r"https?://[^\s<>\"'\)\]]+")
TRAILING = ".,;:!?…"


def extract_urls(text: str) -> list[str]:
    """Вытащить URL из текста, убрав хвостовую пунктуацию."""
    urls = []
    for m in URL_RX.finditer(text or ""):
        url = m.group(0).rstrip(TRAILING)
        urls.append(url)
    return urls


def check_url(url: str) -> tuple[str, str]:
    """Проверить синтаксис URL, вернуть (статус, заметка)."""
    if not re.match(r"^https?://", url):
        return "ошибка", "нет поддерживаемой схемы (http/https)"
    rest = url.split("://", 1)[1]
    if not rest:
        return "ошибка", "пустой адрес после схемы"
    if " " in url:
        return "ошибка", "пробел в адресе"
    host = rest.split("/")[0].split("?")[0].split("#")[0]
    if not host:
        return "ошибка", "не удалось выделить хост"
    if "." not in host:
        return "предупреждение", "в хосте нет точки (локальный адрес?)"
    if host != host.lower():
        return "предупреждение", "хост набран в верхнем регистре"
    if ".." in url:
        return "ошибка", "двойная точка в пути"
    if url.endswith("/") and url.count("/") > 3:
        return "предупреждение", "лишняя косая черта в конце"
    return "ок", "синтаксис корректен"


def verify(text: str) -> list[dict]:
    """Проверить все URL текста, вернуть список записей."""
    urls = extract_urls(text)
    seen: dict[str, int] = {}
    rows = []
    for url in urls:
        seen[url] = seen.get(url, 0) + 1
    for url in urls:
        status, note = check_url(url)
        if seen[url] > 1:
            status = "предупреждение"
            note = f"дубликат, встречается {seen[url]} раз"
        rows.append({"url": url, "status": status, "note": note})
    return rows


def print_table(rows: list[dict]) -> None:
    """Напечатать таблицу источников."""
    if not rows:
        print("источников не найдено")
        return
    width = min(72, max(len(r["url"]) for r in rows))
    print(f"{'источник':<{width}}  статус           заметка")
    for r in rows:
        print(f"{r['url']:<{width}}  {r['status']:<16}  {r['note']}")


def imported_modules() -> set[str]:
    """Имена модулей, которые импортирует этот файл (через AST)."""
    import ast
    tree = ast.parse(Path(__file__).read_text(encoding="utf-8"))
    mods: set[str] = set()
    for node in ast.walk(tree):
        if isinstance(node, ast.Import):
            mods.update(a.name.split(".")[0] for a in node.names)
        elif isinstance(node, ast.ImportFrom) and node.module:
            mods.add(node.module.split(".")[0])
    return mods


def demo() -> int:
    """Показать пример работы."""
    print("=== demo: citation-verifier ===")
    sample = (
        "Источники:\n"
        "1. https://example.com/docs — документация\n"
        "2. https://example.com/docs — повтор\n"
        "3. http://localhost:8080 — локальный сервис\n"
        "4. ftp://files.example.org — неподдерживаемая схема\n"
    )
    rows = verify(sample)
    print_table(rows)
    print(f"всего источников: {len(rows)}")
    return 0


def self_test() -> int:
    """Самопроверка инструмента."""
    rows = verify("см. https://example.com/a и https://example.com/a")
    assert len(rows) == 2, "дубли не собраны в список"
    assert any(r["note"].startswith("дубликат") for r in rows), "дубликат не помечен"
    assert check_url("https://example.com/x")[0] == "ок"
    assert check_url("ftp://example.com")[0] == "ошибка"
    assert check_url("http://localhost")[0] == "предупреждение"
    assert check_url("https://EXAMPLE.com/x")[0] == "предупреждение"
    assert check_url("https://example.com/../x")[0] == "ошибка"
    assert extract_urls("без ссылок") == []
    assert extract_urls("ссылка https://example.com.")[0] == "https://example.com"
    checks = [
        ("URL извлекаются", lambda: len(extract_urls("см. https://example.com/a")) == 1),
        ("дубликат помечается", lambda: any(r["note"].startswith("дубликат") for r in rows)),
        ("корректный URL — ок", lambda: check_url("https://example.com/x")[0] == "ок"),
        ("чужая схема — ошибка", lambda: check_url("ftp://example.com")[0] == "ошибка"),
        ("локальный хост — предупреждение", lambda: check_url("http://localhost")[0] == "предупреждение"),
        ("верхний регистр хоста", lambda: check_url("https://EXAMPLE.com/x")[0] == "предупреждение"),
        ("двойная точка в пути", lambda: check_url("https://example.com/../x")[0] == "ошибка"),
        ("пустой текст без URL", lambda: extract_urls("без ссылок") == []),
        ("хвостовая точка убрана", lambda: extract_urls("ссылка https://example.com.")[0] == "https://example.com"),
        ("таблица печатается", lambda: print_table(rows) is None),
        ("нет сетевых импортов", lambda: not (imported_modules() & {"urllib", "requests", "socket",
                                                                     "http", "httpx", "aiohttp"})),
        ("дубли не теряются", lambda: len(rows) == 2),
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
        description="Проверка ссылок и источников в тексте (без обращения к сети).")
    parser.add_argument("--file", help="файл с источниками")
    parser.add_argument("--text", help="текст с источниками")
    parser.add_argument("--demo", action="store_true", help="быстрый пример работы")
    parser.add_argument("--self-test", action="store_true", help="самопроверка инструмента")
    parser.add_argument("--json", action="store_true", help="вывести результат в JSON")
    args = parser.parse_args()

    if args.self_test:
        return self_test()
    if args.demo:
        return demo()

    text = load_input(args)
    if not text.strip():
        print("нечего проверять: пустой текст (задайте --file, --text или подайте stdin)")
        return 0
    rows = verify(text)
    if args.json:
        print(json.dumps({"sources": rows}, ensure_ascii=False, indent=2))
        return 0
    print_table(rows)
    errors = sum(1 for r in rows if r["status"] == "ошибка")
    print(f"всего источников: {len(rows)}, ошибок: {errors}")
    return 1 if errors else 0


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
