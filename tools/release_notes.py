#!/usr/bin/env python3
"""skill-release-notes — сводка релиза версии навыков.

Собирает данные из tests/eval-report.json, catalog.json и CHANGELOG.md:
  * сколько навыков в релизе и их версии;
  * средний eval-балл и число идеальных навыков;
  * какие навыки изменились (версия или eval-балл отличается от прошлого).

С записью SemVer в CHANGELOG.md: добавьте --version X.Y.Z и --write.

Только стандартная библиотека, без сети.
"""
from __future__ import annotations

import argparse
import datetime as _dt
import json
import re
import sys
from pathlib import Path

sys.dont_write_bytecode = True
sys.path.insert(0, str(Path(__file__).resolve().parent))
from _stkit import (  # noqa: E402
    CHANGELOG_PATH,
    REPORT_PATH,
    ROOT,
    add_common_args,
    eval_report,
    load_catalog,
    read_text,
    run_self_test,
)

PREV_REPORT = ROOT / "tests" / "eval-report.prev.json"
CHANGELOG_LINE = re.compile(r"^\s*-\s+\*\*(?P<slug>[^*]+)\*\*\s+(?P<version>[0-9][^\s(]*)")


def changelog_versions(text: str) -> dict[str, str]:
    """Версии навыков, зафиксированные в CHANGELOG.md."""
    out: dict[str, str] = {}
    for line in text.splitlines():
        m = CHANGELOG_LINE.match(line)
        if m:
            out[m.group("slug").strip()] = m.group("version").strip()
    return out


def collect(root: Path | None = None) -> dict:
    """Собрать сводку релиза."""
    root = root or ROOT
    report = eval_report(REPORT_PATH if root == ROOT else root / "tests" / "eval-report.json")
    catalog = load_catalog(root / "catalog.json")
    changelog = changelog_versions(read_text(CHANGELOG_PATH if root == ROOT else root / "CHANGELOG.md"))

    results = report.get("results") or []
    scores = {r["skill"]: int(r.get("score", 0)) for r in results if r.get("skill")}
    avg = report.get("avg_score")
    if avg is None:
        avg = round(sum(scores.values()) / len(scores), 1) if scores else 0.0
    perfect = report.get("perfect")
    if perfect is None:
        perfect = sum(1 for v in scores.values() if v == 100)

    versions = {}
    for skill in catalog.get("skills") or []:
        versions[skill.get("slug")] = str(skill.get("version") or "")

    changed_version = sorted(
        slug for slug, ver in versions.items()
        if slug in changelog and changelog[slug] != ver
    )
    new_skills = sorted(slug for slug in versions if slug not in changelog)

    prev_scores = {}
    prev_path = (root / "tests" / "eval-report.prev.json")
    if prev_path.exists():
        try:
            prev = json.loads(prev_path.read_text(encoding="utf-8"))
            prev_scores = {r["skill"]: int(r.get("score", 0)) for r in prev.get("results") or []}
        except Exception:
            prev_scores = {}
    changed_eval = sorted(
        slug for slug, score in scores.items()
        if slug in prev_scores and prev_scores[slug] != score
    )

    return {
        "skills": len(versions) or len(scores),
        "eval_avg": avg,
        "eval_perfect": perfect,
        "eval_skills": len(scores),
        "changed_version": changed_version,
        "changed_eval": changed_eval,
        "new_skills": new_skills,
        "versions": versions,
        "scores": scores,
        "worst": sorted(((s, v) for s, v in scores.items() if v < 100), key=lambda x: x[1])[:10],
    }


def format_notes(summary: dict, version: str, date: str | None = None) -> str:
    """Текст записи релиза (SemVer)."""
    date = date or _dt.date.today().isoformat()
    lines = [
        f"## {version} — {date}",
        "",
        f"- навыков в релизе: {summary['skills']}; проверено eval-ом: {summary['eval_skills']}",
        f"- средний eval-балл: {summary['eval_avg']}; идеальных навыков: {summary['eval_perfect']}",
    ]
    changed = sorted(set(summary["changed_version"]) | set(summary["changed_eval"]))
    if changed:
        lines.append("- изменились: " + ", ".join(changed))
    else:
        lines.append("- изменились: нет")
    if summary["new_skills"]:
        lines.append("- новые навыки: " + ", ".join(summary["new_skills"]))
    if summary["worst"]:
        lines.append("- ниже 100 баллов: " + ", ".join(f"{s} ({v})" for s, v in summary["worst"]))
    lines.append("")
    return "\n".join(lines)


def insert_into_changelog(notes: str, path: Path | None = None) -> bool:
    """Вставить запись релиза в CHANGELOG.md (после вступления)."""
    path = path or CHANGELOG_PATH
    text = read_text(path)
    if not text:
        return False
    lines = text.splitlines()
    insert_at = 0
    for i, line in enumerate(lines):
        if line.startswith("# "):
            insert_at = i + 1
            continue
        if insert_at and line.strip() and not line.startswith("-"):
            insert_at = i
            break
    else:
        insert_at = len(lines)
    while insert_at < len(lines) and not lines[insert_at].strip():
        insert_at += 1
    new_lines = lines[:insert_at] + notes.rstrip("\n").splitlines() + [""] + lines[insert_at:]
    path.write_text("\n".join(new_lines).rstrip("\n") + "\n", encoding="utf-8")
    return True


def demo() -> int:
    print("=== demo: skill-release-notes ===")
    summary = collect()
    print(f"навыков: {summary['skills']}, средний eval: {summary['eval_avg']}, идеальных: {summary['eval_perfect']}")
    print(f"изменили версию: {', '.join(summary['changed_version']) or 'нет'}")
    print(f"изменили eval: {', '.join(summary['changed_eval']) or 'нет'}")
    print(f"новые навыки: {', '.join(summary['new_skills']) or 'нет'}")
    print("\nпример записи (SemVer):")
    print(format_notes(summary, "0.9.2", date="2026-12-30"))
    return 0


def self_test() -> int:
    summary = collect()
    notes = format_notes(summary, "9.9.9", date="2000-01-01")
    versions = changelog_versions(read_text(CHANGELOG_PATH))
    with tempfile_copy(CHANGELOG_PATH) as tmp:
        inserted = insert_into_changelog(notes, tmp)
        new_text = read_text(tmp)
    checks = [
        ("сводка собрана", lambda: summary["skills"] > 0),
        ("средний eval посчитан", lambda: isinstance(summary["eval_avg"], (int, float))),
        ("идеальные навыки посчитаны", lambda: summary["eval_perfect"] >= 0),
        ("версии навыков собраны", lambda: len(summary["versions"]) > 0),
        ("CHANGELOG разобран", lambda: len(versions) > 0),
        ("изменённые версии — список", lambda: isinstance(summary["changed_version"], list)),
        ("новые навыки — список", lambda: isinstance(summary["new_skills"], list)),
        ("запись содержит заголовок версии", lambda: "## 9.9.9 — 2000-01-01" in notes),
        ("запись содержит число навыков", lambda: "навыков в релизе" in notes),
        ("запись содержит средний eval", lambda: "средний eval-балл" in notes),
        ("запись вставлена в CHANGELOG", lambda: inserted),
        ("после вставки версия в файле есть", lambda: "## 9.9.9" in new_text),
        ("исходный CHANGELOG не изменён", lambda: "## 9.9.9" not in read_text(CHANGELOG_PATH)),
        ("плохая версия не проходит", lambda: _bad_version()),
        ("worst — список", lambda: isinstance(summary["worst"], list)),
    ]
    return run_self_test(checks)


class tempfile_copy:
    """Простое копирование файла во временный (только стандартная библиотека)."""

    def __init__(self, path: Path):
        self.path = Path(path)
        self.tmp = None

    def __enter__(self) -> Path:
        import tempfile

        fd, name = tempfile.mkstemp(suffix=".md")
        self.tmp = Path(name)
        with open(fd, "w", encoding="utf-8") as fh:
            fh.write(self.path.read_text(encoding="utf-8"))
        return self.tmp

    def __exit__(self, *exc):
        if self.tmp and self.tmp.exists():
            self.tmp.unlink()
        return False


def _bad_version() -> bool:
    return not re.fullmatch(r"\d+\.\d+\.\d+", "1.2")


def main() -> int:
    parser = argparse.ArgumentParser(description="skill-release-notes — сводка версии и запись в CHANGELOG")
    parser.add_argument("--version", help="версия релиза в формате SemVer (например 0.9.2)")
    parser.add_argument("--write", action="store_true", help="записать запись в CHANGELOG.md")
    parser.add_argument("--date", help="дата релиза (ГГГГ-ММ-ДД), по умолчанию сегодня")
    parser.add_argument("--root", help="корень репозитория")
    add_common_args(parser)
    args = parser.parse_args()

    if args.demo:
        return demo()
    if args.self_test:
        return self_test()

    summary = collect(Path(args.root) if args.root else None)
    version = args.version or "0.0.0"
    if not re.fullmatch(r"\d+\.\d+\.\d+", version):
        print("Ошибка: версия должна быть в формате SemVer (X.Y.Z)")
        return 1
    notes = format_notes(summary, version, args.date)
    if args.json:
        out = {k: v for k, v in summary.items() if k not in ("versions", "scores")}
        out["version"] = version
        out["notes"] = notes
        print(json.dumps(out, ensure_ascii=False, indent=2))
    else:
        print(notes)
    if args.write:
        ok = insert_into_changelog(notes)
        print(f"CHANGELOG.md: запись версии {version} {'добавлена' if ok else 'не добавлена'}")
        return 0 if ok else 1
    return 0


if __name__ == "__main__":
    try:
        sys.exit(main())
    except BrokenPipeError:
        sys.exit(0)
