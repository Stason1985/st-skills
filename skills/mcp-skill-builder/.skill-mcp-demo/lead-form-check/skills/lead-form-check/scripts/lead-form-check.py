#!/usr/bin/env python3
"""lead-form-check — Проверка формы заявки: обязательные поля, подписи, отправка

Сгенерирован скилл-билдером. Замените тело функций на свою логику.
"""
from __future__ import annotations

import argparse
import json
from pathlib import Path


def run(text: str = "") -> dict:
    """Полезная нагрузка скилла: офлайн, без сети."""
    value = (text or "").strip()
    return {
        "skill": "lead-form-check",
        "input_chars": len(value),
        "output": value or "lead-form-check: задача выполнена (демо)",
    }


DEMO_TEXT = "Имя: Стас; Телефон: +7 900 000-00-00"


def main(argv: list[str] | None = None) -> int:
    ap = argparse.ArgumentParser(
        prog="lead-form-check",
        description="Проверка формы заявки: обязательные поля, подписи, отправка",
    )
    ap.add_argument("--text", help="входные данные")
    ap.add_argument("--json", action="store_true", help="вывод в JSON")
    ap.add_argument("--demo", action="store_true", help="офлайн-пример")
    args = ap.parse_args(argv)
    if not args.demo and not args.text:
        ap.error("нужен --demo или --text")
        return 2
    result = run(DEMO_TEXT if args.demo else args.text)
    if args.json:
        print(json.dumps(result, ensure_ascii=False, indent=2))
    else:
        print(result["output"])
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
