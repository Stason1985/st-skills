#!/usr/bin/env python3
"""CLI навыка «Конспекты встреч RU».

Точка входа навыка: единый интерфейс --demo / --self-test / --text / --json.
Бизнес-логика — в scripts/meeting_notes/ (core, render, asr).
"""

from __future__ import annotations
import sys as _sys
if "--self-test" in _sys.argv:
    import os as _os
    _sys.path.insert(0, _os.path.dirname(_os.path.abspath(__file__)))
    from _selftest import run_self_test
    raise SystemExit(run_self_test(__file__))

import argparse
import json
import os
import sys

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))

from meeting_notes.core import extract
from meeting_notes.render import render_markdown

HERE = os.path.dirname(os.path.abspath(__file__))
EXAMPLES = os.path.normpath(os.path.join(HERE, "..", "examples"))

DEMO_TEXT = """Иван: Договорились, запускаем лендинг в пятницу.
Мария: Пётр, подготовь макеты до среды.
Пётр: Ок.
Мария: Риск — дизайнер ещё не подтвердил график.
"""


def main(argv=None) -> int:
    p = argparse.ArgumentParser(
        prog="meeting-notes-summarizer",
        description="Конспект русской встречи: решения, задачи, риски, сроки.")
    p.add_argument("--text", help="файл с транскриптом (или - для stdin)")
    p.add_argument("--json", action="store_true", help="печатать JSON вместо Markdown")
    p.add_argument("--demo", action="store_true", help="демо-режим на тестовой встрече")
    p.add_argument("--out", help="каталог для notes.md / notes.json")
    args = p.parse_args(argv)

    if args.demo and not args.text:
        path = os.path.join(EXAMPLES, "meeting-ru.txt")
        text = open(path, encoding="utf-8").read() if os.path.exists(path) else DEMO_TEXT
    elif args.text == "-":
        text = sys.stdin.read()
    elif args.text:
        text = open(args.text, encoding="utf-8").read()
    else:
        p.print_help()
        return 2

    data = extract(text, source="text")
    md = render_markdown(data, transcript=text)
    if args.out:
        os.makedirs(args.out, exist_ok=True)
        with open(os.path.join(args.out, "notes.md"), "w", encoding="utf-8") as fh:
            fh.write(md)
        with open(os.path.join(args.out, "notes.json"), "w", encoding="utf-8") as fh:
            json.dump(data, fh, ensure_ascii=False, indent=2)
    print(json.dumps(data, ensure_ascii=False, indent=2) if args.json else md)
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
