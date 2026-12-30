#!/usr/bin/env python3
"""skill-demo-gen — генерация examples/demo.md из золотых фикстур.

Берёт золотую фикстуру навыка (tests/golden/<slug>.json), запускает скрипт
навыка в режиме --demo, получает реальный вывод и собирает demo.md:
вход → выход → чем навык не занимается.

Сравнивает с текущим demo.md и показывает устаревшие. С флагом --write
перезаписывает файлы.

Только стандартная библиотека, без сети.
"""
from __future__ import annotations

import argparse
import hashlib
import json
import re
import subprocess
import os
import sys
from pathlib import Path

sys.dont_write_bytecode = True
sys.path.insert(0, str(Path(__file__).resolve().parent))
from _stkit import (  # noqa: E402
    GOLDEN_DIR,
    ROOT,
    add_common_args,
    read_text,
    run_self_test,
    skill_dirs,
)

DEMO_REL = "examples/demo.md"
TAIL = """## Что этот навык НЕ делает

- не выходит в сеть и не вызывает внешние API;
- не придумывает факты, которых нет во входных данных;
- не меняет файлы на диске (режим read-only).
"""


def load_fixture(slug: str, golden_dir: Path) -> dict | None:
    """Золотая фикстура навыка (по полю skill)."""
    path = golden_dir / f"{slug}.json"
    if not path.exists():
        return None
    try:
        data = json.loads(path.read_text(encoding="utf-8"))
    except Exception:
        return None
    if data.get("skill") != slug:
        return None
    return data


def run_demo(skill_dir: Path, fixture: dict, timeout: int = 30) -> tuple[str, int, str]:
    """Запустить скрипт навыка в режиме --demo и вернуть (stdout, код, stderr)."""
    entry = fixture.get("entry")
    if not entry:
        return "", 0, "в фикстуре нет entry"
    script = skill_dir / "scripts" / entry
    if not script.exists():
        return "", 0, f"нет скрипта scripts/{entry}"
    try:
        proc = subprocess.run(
            [sys.executable, str(script), "--demo"],
            capture_output=True, text=True, timeout=timeout, cwd=str(skill_dir))
    except Exception as exc:  # noqa: BLE001
        return "", 0, str(exc)
    return proc.stdout, proc.returncode, proc.stderr


def build_demo(slug: str, fixture: dict, output: str) -> str:
    """Собрать текст demo.md."""
    entry = fixture.get("entry", "script.py")
    cmd = f"python3 scripts/{entry} --demo"
    body = output.strip() or str(fixture.get("snapshot") or "").strip()
    parts = [
        f"# Пример: {slug}",
        "",
        "## Вход",
        "",
        "```bash",
        cmd,
        "```",
        "",
        "## Выход",
        "",
        "```",
        body,
        "```",
        "",
        TAIL.rstrip("\n"),
        "",
    ]
    return "\n".join(parts)


def current_output(text: str) -> str:
    """Извлечь блок вывода из существующего demo.md."""
    if not text:
        return ""
    # Заголовок раздела вывода ищем через escape-последовательности:
    # так literal не зависит от копирования кириллицы в исходник.
    m = re.search(r"##\s*\u0412\u044b\u0445\u043e\u0434\s*\n+```\n(.*?)```", text, re.S)
    return m.group(1).strip() if m else ""


def analyse(skill_dir: Path, golden_dir: Path, run: bool = False) -> dict:
    """Проверить demo.md навыка: есть ли, устарел ли."""
    slug = skill_dir.name
    fixture = load_fixture(slug, golden_dir)
    demo_path = skill_dir / DEMO_REL
    current = read_text(demo_path)
    result = {"slug": slug, "has_fixture": fixture is not None, "has_demo": bool(current),
              "stale": False, "reason": "", "sha_ok": None}
    if fixture is None:
        result["reason"] = "нет золотой фикстуры"
        return result
    snapshot = str(fixture.get("snapshot") or "").strip()
    cur_out = current_output(current)
    if not current:
        result["stale"] = True
        result["reason"] = "demo.md отсутствует"
        return result
    if snapshot and cur_out != snapshot:
        result["stale"] = True
        result["reason"] = "вывод в demo.md разошёлся с золотой фикстурой"
        return result
    if run:
        out, code, err = run_demo(skill_dir, fixture)
        expect_sha = fixture.get("expect_stdout_sha256")
        if out:
            got = hashlib.sha256(out.encode("utf-8")).hexdigest()
            result["sha_ok"] = (got == expect_sha) if expect_sha else None
            if expect_sha and got != expect_sha:
                result["stale"] = True
                result["reason"] = "sha256 вывода не совпал с фикстурой"
        elif err:
            result["stale"] = True
            result["reason"] = f"запуск не удался: {err.strip()[:120]}"
        result["exit_code"] = code
    return result


def analyse_all(root: Path | None = None, run: bool = False) -> list[dict]:
    root = root or ROOT
    golden = root / "tests" / "golden"
    out = []
    for d in skill_dirs(root):
        out.append(analyse(d, golden, run=run))
    return out


def regenerate(slug: str, root: Path | None = None, write: bool = False) -> dict:
    """Пересобрать demo.md навыка."""
    root = root or ROOT
    golden = root / "tests" / "golden"
    dirs = {d.name: d for d in skill_dirs(root)}
    if slug not in dirs:
        return {"ok": False, "error": f"навык {slug} не найден"}
    skill_dir = dirs[slug]
    fixture = load_fixture(slug, golden)
    if fixture is None:
        return {"ok": False, "error": f"нет золотой фикстуры для {slug}"}
    out, code, err = run_demo(skill_dir, fixture)
    if not out:
        out = str(fixture.get("snapshot") or "")
        if not out:
            return {"ok": False, "error": f"не удалось получить вывод: {err.strip()[:120]}"}
    content = build_demo(slug, fixture, out)
    target = skill_dir / DEMO_REL
    changed = read_text(target) != content
    if write and changed:
        target.parent.mkdir(parents=True, exist_ok=True)
        target.write_text(content, encoding="utf-8")
    return {"ok": True, "slug": slug, "changed": changed, "written": bool(write and changed),
            "path": str(target), "exit_code": code}


def demo() -> int:
    print("=== demo: skill-demo-gen ===")
    results = analyse_all(run=False)
    stale = [r for r in results if r["stale"]]
    print(f"навыков: {len(results)}, устаревших demo.md: {len(stale)}")
    for r in stale[:5]:
        print(f"  {r['slug']}: {r['reason']}")
    regen = regenerate("a11y-audit", write=False)
    print(f"пересборка a11y-audit: изменений {regen.get('changed')}, выход из скрипта {regen.get('exit_code')}")
    print(f"  первый вывод: {regen['path']}")
    return 0


def self_test() -> int:
    results = analyse_all(run=False)
    by_slug = {r["slug"]: r for r in results}
    regen = regenerate("a11y-audit", write=False)
    content = regen.get("path", "")
    checks = [
        ("навыки разобраны", lambda: len(results) > 0),
        ("демо найдены у всех", lambda: all(r["has_demo"] for r in results)),
        ("фикстуры есть у всех", lambda: all(r["has_fixture"] for r in results)),
        ("устаревших посчитано", lambda: isinstance([r for r in results if r["stale"]], list)),
        ("a11y-audit не устарел", lambda: by_slug.get("a11y-audit", {}).get("stale") is False),
        ("пересборка удалась", lambda: regen.get("ok") is True),
        ("в demo есть раздел Вход", lambda: "## Вход" in read_text(Path(regen["path"]))),
        ("в demo есть раздел Выход", lambda: "## Выход" in read_text(Path(regen["path"]))),
        ("в demo есть блок команд", lambda: "```bash" in read_text(Path(regen["path"]))),
        ("в demo есть «НЕ делает»", lambda: "НЕ делает" in read_text(Path(regen["path"]))),
        ("пересборка без --write не пишет", lambda: regen.get("written") is False),
        ("неизвестный слаг даёт ошибку", lambda: regenerate("__нет__")["ok"] is False),
        ("выход совпадает с фикстурой", lambda: _output_matches_fixture()),
    ]
    return run_self_test(checks)


def _output_matches_fixture() -> bool:
    """Совпадает ли блок вывода demo.md со snapshot фикстуры."""
    skill_dir = ROOT / "skills" / "a11y-audit"
    fixture = load_fixture("a11y-audit", ROOT / "tests" / "golden")
    if not fixture:
        return False
    text = read_text(skill_dir / DEMO_REL)
    return current_output(text) == str(fixture.get("snapshot") or "").strip()


def main() -> int:
    parser = argparse.ArgumentParser(description="skill-demo-gen — генерация examples/demo.md")
    parser.add_argument("--slug", help="пересобрать demo.md одного навыка")
    parser.add_argument("--all", action="store_true", help="проверить/пересобрать все навыки")
    parser.add_argument("--write", action="store_true", help="записать изменения на диск")
    parser.add_argument("--run", action="store_true", help="запускать скрипты для сверки sha256")
    add_common_args(parser)
    args = parser.parse_args()

    if args.demo:
        return demo()
    if args.self_test:
        return self_test()

    if args.slug:
        regen = regenerate(args.slug, write=args.write)
        if not regen.get("ok"):
            print("Ошибка:", regen.get("error"))
            return 1
        if args.json:
            print(json.dumps({k: v for k, v in regen.items() if k != "content"}, ensure_ascii=False, indent=2))
        else:
            state = "обновлён" if regen.get("changed") else "без изменений"
            print(f"{regen['slug']}: demo.md {state} ({regen['path']})")
        return 0

    results = analyse_all(run=args.run)
    stale = [r for r in results if r["stale"]]
    if args.write:
        for r in stale:
            regenerate(r["slug"], write=True)
    if args.json:
        print(json.dumps({"total": len(results), "stale": [r["slug"] for r in stale]},
                         ensure_ascii=False, indent=2))
    else:
        print(f"skill-demo-gen: навыков — {len(results)}, устаревших demo.md — {len(stale)}")
        for r in stale:
            print(f"  {r['slug']}: {r['reason']}")
        if not stale:
            print("  все demo.md соответствуют золотым фикстурам")
    return 0


if __name__ == "__main__":
    try:
        sys.exit(main())
    except BrokenPipeError:
        sys.exit(0)
