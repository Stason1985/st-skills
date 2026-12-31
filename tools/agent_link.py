#!/usr/bin/env python3
"""agent-link — материализация слоя ``.agents/skills`` из индекса ``.agents/skills.json``.

Зачем: слой навыков для Codex и OpenClaw — это каталог ``.agents/skills/<slug>``
с файлом ``SKILL.md`` внутри. Раньше там лежали симлинки на ``../../skills/<slug>``,
и репозиторий нельзя было опубликовать как обычные файлы (GitHub Contents API
не умеет создавать симлинки). Теперь канонический источник — обычные файлы в
``skills/<slug>``, а ``.agents/skills.json`` — компактный индекс. Слой
разворачивается одной командой, обычными файлами или ссылками.

Команды:
  agent-link.py --list                 показать навыки из индекса
  agent-link.py --target DIR           развернуть слой в DIR (по умолчанию .agents/skills)
  agent-link.py --target DIR --copy    развернуть копиями файлов (без симлинков)
  agent-link.py --check                проверить индекс и текущий слой

Только стандартная библиотека, без сети.
"""
from __future__ import annotations

import argparse
import json
import os
import shutil
import sys
from pathlib import Path

sys.dont_write_bytecode = True
sys.path.insert(0, str(Path(__file__).resolve().parent))

ROOT = Path(__file__).resolve().parent.parent
INDEX = ROOT / ".agents" / "skills.json"
SKILLS_DIR = ROOT / "skills"
DEFAULT_TARGET = ROOT / ".agents" / "skills"


def load_index() -> dict:
    if not INDEX.exists():
        raise SystemExit(f"Файл не найден: {INDEX.relative_to(ROOT)}")
    return json.loads(INDEX.read_text(encoding="utf-8"))


def entries() -> list[dict]:
    data = load_index()
    out = []
    for item in data.get("skills", []):
        slug = str(item.get("slug", "")).strip()
        if slug:
            out.append({"slug": slug, "path": str(item.get("path") or f"skills/{slug}")})
    return out


def check() -> list[str]:
    """Расхождения индекса, каталога skills/ и развёрнутого слоя."""
    problems: list[str] = []
    try:
        items = entries()
    except SystemExit as exc:
        return [str(exc)]
    indexed = {i["slug"] for i in items}
    on_disk = {p.name for p in SKILLS_DIR.iterdir() if (p / "SKILL.md").exists()} if SKILLS_DIR.is_dir() else set()
    for slug in sorted(on_disk - indexed):
        problems.append(f"индекс: нет навыка «{slug}»")
    for slug in sorted(indexed - on_disk):
        problems.append(f"индекс: навык «{slug}» отсутствует в skills/")
    for item in items:
        src = ROOT / item["path"]
        if not (src / "SKILL.md").exists():
            problems.append(f"индекс: у «{item['slug']}» нет SKILL.md в {item['path']}")
    layer = DEFAULT_TARGET
    if layer.is_dir():
        present = {p.name for p in layer.iterdir() if not p.name.startswith(".")}
        for slug in sorted(present - indexed):
            problems.append(f".agents/skills: лишний каталог «{slug}»")
        for slug in sorted(indexed - present):
            problems.append(f".agents/skills: не развёрнут навык «{slug}» (python3 tools/agent_link.py)")
    return problems


def materialize(target: Path, use_copy: bool) -> tuple[int, int]:
    items = entries()
    target.mkdir(parents=True, exist_ok=True)
    ok = 0
    fail = 0
    for item in items:
        src = (ROOT / item["path"]).resolve()
        dst = target / item["slug"]
        if not src.is_dir():
            print(f"  ✗ {item['slug']}: нет каталога {item['path']}")
            fail += 1
            continue
        if dst.is_symlink() or dst.exists():
            if dst.is_symlink() or dst.is_file():
                dst.unlink()
            else:
                shutil.rmtree(dst)
        try:
            if use_copy:
                shutil.copytree(src, dst)
            else:
                os.symlink(os.path.relpath(src, target), dst, target_is_directory=True)
        except OSError as exc:
            print(f"  ✗ {item['slug']}: {exc}")
            fail += 1
            continue
        ok += 1
    return ok, fail


def main() -> int:
    parser = argparse.ArgumentParser(description="Слой .agents/skills из индекса .agents/skills.json.")
    parser.add_argument("--list", action="store_true", help="показать навыки индекса")
    parser.add_argument("--target", default=str(DEFAULT_TARGET), help="каталог слоя")
    parser.add_argument("--copy", action="store_true", help="копировать файлы вместо симлинков")
    parser.add_argument("--check", action="store_true", help="проверить индекс и слой")
    args = parser.parse_args()

    if args.check:
        problems = check()
        for p in problems:
            print(p)
        print(f"ошибок: {len(problems)}")
        return 1 if problems else 0

    if args.list:
        for item in entries():
            print(f"  {item['slug']:<28} {item['path']}")
        print(f"\nвсего: {len(entries())}")
        return 0

    target = Path(args.target).resolve()
    print(f"Материализация слоя навыков: {target}")
    ok, fail = materialize(target, args.copy)
    print(f"Готово: {ok}, с ошибками: {fail}")
    return 1 if fail else 0


if __name__ == "__main__":
    sys.exit(main())
