#!/usr/bin/env python3
"""skill-packager — сборка навыка (или всех навыков) в zip-архив.

Правила:
  * в архив попадают только файлы навыка (каталог `<slug>/...`);
  * `__pycache__`, `*.pyc` и служебные файлы исключаются (ClawHub их отвергает);
  * перед упаковкой прогоняется skill-lint: если у навыка есть ошибки — сборка
    прерывается (публикация заблокирована);
  * результат пишется в dist/ (или в каталог из --out).

Только стандартная библиотека, без сети.
"""
from __future__ import annotations

import argparse
import json
import os
import sys
import tempfile
import zipfile
from pathlib import Path

sys.dont_write_bytecode = True
sys.path.insert(0, str(Path(__file__).resolve().parent))
from _stkit import (  # noqa: E402
    DIST_DIR,
    add_common_args,
    load_yaml,
    run_self_test,
    skill_dirs,
)
import lint_skills  # noqa: E402

SKIP_NAMES = {".DS_Store", "Thumbs.db"}
SKIP_SUFFIX = {".pyc", ".pyo", ".orig", ".rej"}


def skill_version(directory: Path) -> str:
    data = load_yaml(directory / "skill.yaml")
    version = data.get("version") or "0.0.0"
    return str(version)


def collect_files(directory: Path) -> list[Path]:
    """Файлы навыка, которые идут в архив."""
    out = []
    for p in sorted(directory.rglob("*")):
        if not p.is_file():
            continue
        if "__pycache__" in p.parts:
            continue
        if p.suffix in SKIP_SUFFIX or p.name in SKIP_NAMES:
            continue
        out.append(p)
    return out


def build_zip(directory: Path, out_dir: Path) -> tuple[Path, list[str]]:
    """Собрать zip навыка. Возвращает путь и список имён внутри архива."""
    out_dir.mkdir(parents=True, exist_ok=True)
    slug = directory.name
    version = skill_version(directory)
    target = out_dir / f"{slug}-{version}.zip"
    names = []
    with zipfile.ZipFile(target, "w", compression=zipfile.ZIP_DEFLATED) as zf:
        for p in collect_files(directory):
            arc = f"{slug}/{p.relative_to(directory).as_posix()}"
            zf.write(p, arc)
            names.append(arc)
    return target, names


def package_skills(root: Path | None = None, slugs: list[str] | None = None,
                   out_dir: Path | None = None, skip_lint: bool = False) -> dict:
    """Упаковать навыки. Возвращает отчёт."""
    root = root or Path(__file__).resolve().parents[1]
    out_dir = out_dir or (root / "dist")
    dirs = skill_dirs(root)
    if slugs:
        wanted = set(slugs)
        dirs = [d for d in dirs if d.name in wanted]
    lint_report = {"skipped": True}
    if not skip_lint:
        lint_report = lint_skills.lint(root)
        broken = {r["slug"] for r in lint_report["results"] if not r["ok"]}
        if broken:
            return {
                "ok": False,
                "error": "lint не пройден: " + ", ".join(sorted(broken)),
                "lint": lint_report,
                "packages": [],
            }
    packages = []
    for d in dirs:
        target, names = build_zip(d, out_dir)
        packages.append({
            "slug": d.name,
            "version": skill_version(d),
            "path": str(target),
            "files": len(names),
            "bytes": target.stat().st_size,
        })
    return {"ok": True, "out_dir": str(out_dir), "packages": packages, "lint": lint_report}


def print_report(report: dict) -> None:
    if not report.get("ok"):
        print("Сборка прервана:", report.get("error"))
        return
    print(f"skill-packager: собрано архивов — {len(report['packages'])}")
    for p in report["packages"]:
        print(f"  {p['slug']} {p['version']}: {p['path']} ({p['files']} файлов, {p['bytes']} байт)")


def demo() -> int:
    print("=== demo: skill-packager ===")
    with tempfile.TemporaryDirectory() as tmp:
        report = package_skills(slugs=["a11y-audit"], out_dir=Path(tmp))
        print_report(report)
        if report["packages"]:
            import zipfile

            with zipfile.ZipFile(report["packages"][0]["path"]) as zf:
                names = zf.namelist()
            print("  содержимое архива (первые 5):")
            for n in names[:5]:
                print(f"    {n}")
            print(f"  __pycache__ в архиве: {any('__pycache__' in n for n in names)}")
    print("demo завершён, временные файлы удалены")
    return 0


def self_test() -> int:
    root = Path(__file__).resolve().parents[1]
    with tempfile.TemporaryDirectory() as tmp:
        out = Path(tmp)
        one = package_skills(slugs=["a11y-audit"], out_dir=out)
        allp = package_skills(out_dir=out)
        checks = [
            ("архив одного навыка собран", lambda: one["ok"] and len(one["packages"]) == 1),
            ("имя архива содержит слаг", lambda: "a11y-audit" in one["packages"][0]["path"]),
            ("в архиве есть SKILL.md", lambda: "a11y-audit/SKILL.md" in _names(one["packages"][0]["path"])),
            ("в архиве нет __pycache__", lambda: not any("__pycache__" in n for n in _names(one["packages"][0]["path"]))),
            ("в архиве нет .pyc", lambda: not any(n.endswith(".pyc") for n in _names(one["packages"][0]["path"]))),
            ("в архиве есть manifest.yaml", lambda: "a11y-audit/manifest.yaml" in _names(one["packages"][0]["path"])),
            ("все навыки упакованы", lambda: allp["ok"] and len(allp["packages"]) == len(skill_dirs(root))),
            ("lint отработал", lambda: allp["lint"].get("skills", 0) > 0),
            ("файл архива существует", lambda: Path(one["packages"][0]["path"]).exists()),
            ("размер архива больше нуля", lambda: one["packages"][0]["bytes"] > 0),
            ("лишние слагаги игнорируются",
             lambda: package_skills(slugs=["__нет__"], out_dir=out)["packages"] == []),
            ("ошибка lint останавливает сборку",
             lambda: _lint_stops_packaging(out)),
        ]
        return run_self_test(checks)


def _names(archive: str) -> list[str]:
    with zipfile.ZipFile(archive) as zf:
        return zf.namelist()


def _lint_stops_packaging(out: Path) -> bool:
    """Симуляция: lint с ошибкой должен прервать сборку."""
    original = lint_skills.lint

    def broken_lint(*args, **kwargs):
        rep = original(*args, **kwargs)
        rep["results"] = [dict(r, ok=False, errors=1) for r in rep["results"]]
        rep["errors"] = len(rep["results"])
        return rep

    lint_skills.lint = broken_lint
    try:
        report = package_skills(slugs=["a11y-audit"], out_dir=out, skip_lint=False)
    finally:
        lint_skills.lint = original
    return report.get("ok") is False and "lint не пройден" in report.get("error", "")


def main() -> int:
    parser = argparse.ArgumentParser(description="skill-packager — zip-пакеты навыков S.T. Skills")
    parser.add_argument("--slug", action="append", help="слаг навыка (можно указать несколько раз)")
    parser.add_argument("--all", action="store_true", help="упаковать все навыки")
    parser.add_argument("--out", help="каталог для архивов (по умолчанию dist/)")
    parser.add_argument("--skip-lint", action="store_true", help="не запускать lint перед сборкой")
    add_common_args(parser)
    args = parser.parse_args()

    if args.demo:
        return demo()
    if args.self_test:
        return self_test()

    if not args.slug and not args.all:
        parser.error("укажите --slug или --all")
    out = Path(args.out) if args.out else DIST_DIR
    report = package_skills(slugs=args.slug, out_dir=out, skip_lint=args.skip_lint)
    if args.json:
        report.pop("lint", None)
        print(json.dumps(report, ensure_ascii=False, indent=2))
    else:
        print_report(report)
    return 0 if report.get("ok") else 1


if __name__ == "__main__":
    sys.exit(main())
