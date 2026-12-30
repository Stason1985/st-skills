#!/usr/bin/env python3
"""license-checker — проверка лицензий и чужих фрагментов в навыках.

Проверяет:
  * корневой LICENSE репозитория — MIT;
  * в каждом навыке лицензия в manifest.yaml / skill.yaml / frontmatter SKILL.md
    согласована и равна MIT;
  * в SKILL.md и README.md нет чужих лицензий (Apache, GPL, BSD, MPL, CC, ...)
    и маркеров «All rights reserved», «Copyright (c) <чужое имя>»;
  * нет SPDX-идентификаторов, отличных от MIT.

Только стандартная библиотека, без сети.
"""
from __future__ import annotations

import argparse
import json
import re
import sys
from pathlib import Path

sys.dont_write_bytecode = True
sys.path.insert(0, str(Path(__file__).resolve().parent))
import _mini_yaml as mini_yaml  # noqa: E402
from _stkit import (  # noqa: E402
    LICENSE_PATH,
    ROOT,
    add_common_args,
    frontmatter,
    read_text,
    run_self_test,
    skill_dirs,
)

EXPECTED = "MIT"

FOREIGN_LICENSES = [
    (r"\bApache\b[^.\n]{0,30}\b2\.0\b", "Apache-2.0"),
    (r"\bGNU\s+General\s+Public\s+License\b", "GPL"),
    (r"\bGPLv?[23]\b", "GPL"),
    (r"\bAGPL\b", "AGPL"),
    (r"\bLGPL\b", "LGPL"),
    (r"\bMozilla\s+Public\s+License\b", "MPL"),
    (r"\bMPL\s*2\.0\b", "MPL"),
    (r"\bBSD[-\s]+(?:2|3)[-\s]Clause\b", "BSD"),
    (r"\bCreative\s+Commons\b", "Creative Commons"),
    (r"\bCC\s+BY(?:-NC)?(?:-SA)?\b", "Creative Commons"),
    (r"\bAll\s+rights\s+reserved\b", "All rights reserved"),
    (r"\bUnlicense\b", "Unlicense"),
    (r"\bWTFPL\b", "WTFPL"),
]

COPY_MARKERS = [
    (r"\bCopyright\s*\(c\)\s*(?!\s*2026\s+Stas\s+Shakun)[^\n]{0,80}", "чужой copyright"),
    (r"\bSPDX-License-Identifier:\s*([A-Za-z0-9\.\-\+]+)", "SPDX-идентификатор"),
    (r"(?i)\b(перевод|translation)\s+с\s+(английского|немецкого|французского)\b", "перевод чужого текста"),
    (r"(?i)\boriginal\s+(source|text)\s*[:\s]", "указание на оригинал"),
    (r"(?i)\bsee\s+original\s+(project|source|repo)\b", "указание на оригинал"),
]

CHECK_FILES = ("SKILL.md", "SKILL.en.md", "README.md", "README.en.md")


def check_repo_license(root: Path | None = None) -> list[dict]:
    """Проверка корневого LICENSE."""
    root = root or ROOT
    path = root / "LICENSE"
    if not path.exists():
        return [{"level": "ERROR", "message": "нет корневого LICENSE"}]
    text = read_text(path)
    if "MIT License" not in text:
        return [{"level": "ERROR", "message": "корневой LICENSE не MIT"}]
    return []


def check_skill(directory: Path) -> list[dict]:
    """Проверка лицензии одного навыка."""
    slug = directory.name
    problems: list[dict] = []

    manifest = {}
    mpath = directory / "manifest.yaml"
    if mpath.exists():
        try:
            manifest = mini_yaml.load_path(mpath) or {}
        except Exception as exc:  # noqa: BLE001
            problems.append({"level": "ERROR", "message": f"manifest.yaml не разобран: {exc}"})
    lic = str(manifest.get("license") or "")
    if not lic:
        problems.append({"level": "ERROR", "message": "в manifest.yaml нет license"})
    elif lic.upper() != EXPECTED:
        problems.append({"level": "ERROR", "message": f"manifest.yaml: лицензия {lic}, ожидалась {EXPECTED}"})

    skill_yaml = {}
    spath = directory / "skill.yaml"
    if spath.exists():
        try:
            skill_yaml = mini_yaml.load_path(spath) or {}
        except Exception:
            skill_yaml = {}
    s_lic = str(skill_yaml.get("license") or "")
    if s_lic and s_lic.upper() != EXPECTED:
        problems.append({"level": "ERROR", "message": f"skill.yaml: лицензия {s_lic}, ожидалась {EXPECTED}"})
    elif not s_lic:
        problems.append({"level": "WARNING", "message": "в skill.yaml нет поля license"})

    fm = frontmatter(read_text(directory / "SKILL.md"))
    f_lic = str(fm.get("license") or "")
    if not f_lic:
        problems.append({"level": "WARNING", "message": "в frontmatter SKILL.md нет license"})
    elif f_lic.upper() != EXPECTED:
        problems.append({"level": "ERROR", "message": f"SKILL.md: лицензия {f_lic}, ожидалась {EXPECTED}"})

    local = directory / "LICENSE"
    if local.exists():
        text = read_text(local)
        if "MIT License" not in text:
            problems.append({"level": "ERROR", "message": "локальный LICENSE навыка не MIT"})

    for rel in CHECK_FILES:
        path = directory / rel
        if not path.exists():
            continue
        text = read_text(path)
        for pattern, label in FOREIGN_LICENSES:
            for m in re.finditer(pattern, text):
                problems.append({"level": "ERROR",
                                 "message": f"{rel}: чужая лицензия «{m.group(0).strip()}» ({label})"})
        for pattern, label in COPY_MARKERS:
            for m in re.finditer(pattern, text):
                snippet = " ".join(m.group(0).split())[:80]
                if label == "SPDX-идентификатор":
                    if (m.group(1) or "").upper() != EXPECTED:
                        problems.append({"level": "ERROR",
                                         "message": f"{rel}: SPDX-License-Identifier={m.group(1)}"})
                    continue
                problems.append({"level": "ERROR", "message": f"{rel}: {label} — «{snippet}»"})
    return problems


def check_all(root: Path | None = None) -> dict:
    root = root or ROOT
    results = []
    for d in skill_dirs(root):
        problems = check_skill(d)
        errors = sum(1 for p in problems if p["level"] == "ERROR")
        warns = sum(1 for p in problems if p["level"] == "WARNING")
        results.append({"slug": d.name, "ok": errors == 0, "errors": errors,
                        "warnings": warns, "problems": problems})
    repo_problems = check_repo_license(root)
    return {
        "root": str(root),
        "license": EXPECTED,
        "repo_problems": repo_problems,
        "skills": len(results),
        "ok": sum(1 for r in results if r["ok"]),
        "errors": sum(r["errors"] for r in results) + len(repo_problems),
        "warnings": sum(r["warnings"] for r in results),
        "results": results,
    }


def print_report(report: dict) -> None:
    print(f"license-checker: лицензия репозитория и навыков — {report['license']}")
    for problem in report["repo_problems"]:
        print(f"  [репозиторий][{problem['level']}] {problem['message']}")
    for r in report["results"]:
        if r["ok"] and not r["problems"]:
            continue
        print(f"  {r['slug']}: {'OK' if r['ok'] else 'ЕСТЬ ОШИБКИ'}")
        for p in r["problems"]:
            print(f"    [{p['level']}] {p['message']}")
    print(f"Итог: навыков — {report['skills']}, без ошибок — {report['ok']}, ошибок — {report['errors']}, предупреждений — {report['warnings']}")


def demo() -> int:
    print("=== demo: license-checker ===")
    report = check_all()
    print(f"ожидаемая лицензия: {report['license']}")
    print(f"навыков проверено: {report['skills']}")
    print(f"ошибок: {report['errors']}, предупреждений: {report['warnings']}")
    for r in report["results"]:
        for p in r["problems"]:
            print(f"  {r['slug']}: [{p['level']}] {p['message']}")
            break
        else:
            continue
        break
    print(f"корневой LICENSE: {'MIT' if not report['repo_problems'] else 'проблемы'}")
    return 0


def self_test() -> int:
    report = check_all()
    by_slug = {r["slug"]: r for r in report["results"]}
    temp_license = "Apache License, Version 2.0\n"
    checks = [
        ("навыки проверены", lambda: report["skills"] > 0),
        ("ошибок нет", lambda: report["errors"] == 0),
        ("предупреждения посчитаны", lambda: report["warnings"] == sum(r["warnings"] for r in report["results"])),
        ("a11y-audit без ошибок", lambda: by_slug.get("a11y-audit", {}).get("ok") is True),
        ("root LICENSE — MIT", lambda: not report["repo_problems"]),
        ("чужая лицензия ловится", lambda: _detect_foreign(temp_license)),
        ("MIT не считается чужой", lambda: not _detect_foreign("MIT License\nCopyright (c) 2026 Stas Shakun\n")),
        ("BSD-3-Clause ловится", lambda: _detect_foreign("This is BSD-3-Clause licensed")),
        ("GPL ловится", lambda: _detect_foreign("GNU General Public License v3")),
        ("CC BY-NC ловится", lambda: _detect_foreign("CC BY-NC-SA 4.0")),
        ("All rights reserved ловится", lambda: _detect_foreign("All rights reserved.")),
        ("чужой copyright ловится", lambda: _detect_foreign("Copyright (c) 2019 Someone Else")),
        ("свой copyright не ловится", lambda: not _detect_foreign("Copyright (c) 2026 Stas Shakun")),
        ("SPDX не-MIT ловится", lambda: _detect_foreign("SPDX-License-Identifier: GPL-3.0")),
        ("все проблемы имеют уровень",
         lambda: all(p["level"] in ("ERROR", "WARNING") for r in report["results"] for p in r["problems"])),
    ]
    return run_self_test(checks)


def _detect_foreign(text: str) -> bool:
    """Есть ли в тексте чужая лицензия или маркер копипасты."""
    for pattern, _label in FOREIGN_LICENSES:
        if re.search(pattern, text):
            return True
    for pattern, label in COPY_MARKERS:
        for m in re.finditer(pattern, text):
            if label == "SPDX-идентификатор":
                if (m.group(1) or "").upper() != EXPECTED:
                    return True
                continue
            return True
    return False


def main() -> int:
    parser = argparse.ArgumentParser(description="license-checker — проверка лицензий навыков")
    parser.add_argument("--root", help="корень репозитория")
    add_common_args(parser)
    args = parser.parse_args()

    if args.demo:
        return demo()
    if args.self_test:
        return self_test()

    report = check_all(Path(args.root) if args.root else None)
    if args.json:
        print(json.dumps(report, ensure_ascii=False, indent=2))
    else:
        print_report(report)
    return 1 if report["errors"] else 0


if __name__ == "__main__":
    try:
        sys.exit(main())
    except BrokenPipeError:
        sys.exit(0)
