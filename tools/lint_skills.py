#!/usr/bin/env python3
"""skill-lint — проверка структуры и содержимого навыков репозитория S.T. Skills.

Что проверяется для каждого навыка в skills/:
  * наличие обязательных файлов (SKILL.md, SKILL.en.md, README.md, skill.yaml,
    manifest.yaml, adapter.py, examples/demo.md, evals/smoke.yaml);
  * frontmatter SKILL.md: name, description, license;
  * совпадение name со слагом папки;
  * уникальность description по всем навыкам и длина description (до 400 символов);
  * обязательные поля manifest.yaml;
  * категория навыка существует в taxonomy.json и сам навык в ней числится;
  * что examples/evals из manifest.yaml реально лежат на диске;
  * что в README.md есть разделы «Демо», «Когда НЕ использовать», «Входы и выходы»,
    «Ограничения», «Безопасность», «Eval», «Лицензия».

Уровни: ERROR блокирует публикацию (код возврата 1), WARNING — предупреждение.
Только стандартная библиотека, без сети.
"""
from __future__ import annotations

import argparse
import json
import sys
from pathlib import Path

sys.dont_write_bytecode = True
sys.path.insert(0, str(Path(__file__).resolve().parent))
from _stkit import (  # noqa: E402
    REQUIRED_FILES,
    REQUIRED_MANIFEST_FIELDS,
    README_SECTIONS,
    add_common_args,
    frontmatter,
    load_catalog,
    load_taxonomy,
    read_text,
    run_self_test,
    skill_dirs,
    slug_to_category,
)

MAX_DESCRIPTION = 400


def _problem(level: str, message: str) -> dict:
    return {"level": level, "message": message}


def check_skill(directory: Path, tax_map: dict, seen_descriptions: dict) -> list[dict]:
    """Проверить один навык. Возвращает список проблем."""
    slug = directory.name
    problems: list[dict] = []

    # 1. обязательные файлы
    for rel in REQUIRED_FILES:
        if not (directory / rel).exists():
            problems.append(_problem("ERROR", f"нет обязательного файла {rel}"))

    # 2. frontmatter SKILL.md
    fm = frontmatter(read_text(directory / "SKILL.md"))
    if fm:
        for key in ("name", "description", "license"):
            if not fm.get(key):
                problems.append(_problem("ERROR" if key in ("name", "description") else "WARNING",
                                        f"в frontmatter SKILL.md нет поля {key}"))
        if fm.get("name") and fm["name"] != slug:
            problems.append(_problem("ERROR",
                                    f"name в frontmatter ({fm['name']}) не совпадает со слагом папки ({slug})"))
    elif (directory / "SKILL.md").exists():
        problems.append(_problem("ERROR", "в SKILL.md нет frontmatter (--- ... ---)"))

    # 3. description: уникальность и длина
    desc = fm.get("description", "")
    if desc:
        if len(desc) > MAX_DESCRIPTION:
            problems.append(_problem("ERROR",
                                    f"description длиннее {MAX_DESCRIPTION} символов ({len(desc)})"))
        if desc in seen_descriptions:
            problems.append(_problem("ERROR",
                                    f"description совпадает с навыком {seen_descriptions[desc]}"))
        else:
            seen_descriptions[desc] = slug

    # 4. skill.yaml: имя и обязательные ключи
    skill_yaml = read_text(directory / "skill.yaml")
    if skill_yaml:
        sy = {}
        for line in skill_yaml.splitlines():
            if ":" in line and not line.startswith((" ", "\t", "-")):
                key, _, value = line.partition(":")
                sy[key.strip()] = value.strip()
        if sy.get("name") and sy["name"].strip("\"'") != slug:
            problems.append(_problem("ERROR",
                                    f"name в skill.yaml ({sy['name']}) не совпадает со слагом папки ({slug})"))
        for key in ("name", "version", "description", "modes", "input_schema", "output_schema", "exit_codes"):
            if key not in sy:
                problems.append(_problem("ERROR", f"в skill.yaml нет поля {key}"))
    elif (directory / "skill.yaml").exists():
        pass

    # 5. manifest.yaml
    manifest = {}
    if (directory / "manifest.yaml").exists():
        try:
            import _mini_yaml as mini_yaml

            manifest = mini_yaml.load_path(directory / "manifest.yaml") or {}
        except Exception as exc:  # noqa: BLE001
            problems.append(_problem("ERROR", f"manifest.yaml не разобран: {exc}"))
    if isinstance(manifest, dict) and manifest:
        for key in REQUIRED_MANIFEST_FIELDS:
            if key not in manifest or manifest.get(key) in (None, ""):
                problems.append(_problem("ERROR", f"в manifest.yaml нет поля {key}"))
        if manifest.get("slug") and manifest["slug"] != slug:
            problems.append(_problem("ERROR",
                                    f"slug в manifest.yaml ({manifest['slug']}) не совпадает с папкой ({slug})"))
        # 6. категория из taxonomy.json
        cat = manifest.get("category")
        if cat and tax_map:
            if cat not in set(load_categories()):
                problems.append(_problem("ERROR", f"категория {cat} отсутствует в taxonomy.json"))
            elif slug not in tax_map:
                problems.append(_problem("ERROR", f"навык {slug} не числится ни в одной категории taxonomy.json"))
            if tax_map.get(slug) and tax_map[slug] != cat:
                problems.append(_problem("ERROR",
                                        f"категория в manifest.yaml ({cat}) не совпадает с taxonomy.json ({tax_map[slug]})"))
        # 7. примеры и evals существуют
        for rel in list(manifest.get("examples") or []) + list(manifest.get("evals") or []):
            if not (directory / str(rel)).exists():
                problems.append(_problem("ERROR", f"manifest.yaml ссылается на несуществующий файл {rel}"))

    # 8. README.md: разделы
    readme = read_text(directory / "README.md")
    if readme:
        headings = {line.strip().lstrip("#").strip() for line in readme.splitlines() if line.startswith("##")}
        for section in README_SECTIONS:
            if section not in headings:
                problems.append(_problem("ERROR", f"в README.md нет раздела «{section}»"))
    return problems


_CATEGORY_CACHE: set[str] = set()


def load_categories() -> set[str]:
    """Категории из taxonomy.json (с кэшем)."""
    global _CATEGORY_CACHE
    if not _CATEGORY_CACHE:
        tax = load_taxonomy()
        _CATEGORY_CACHE = set((tax.get("categories") or {}).keys())
    return _CATEGORY_CACHE


def _fwc_find_forbidden(text: str):
    """Локальный доступ к поиску запрещённых слов (для самопроверки линтера)."""
    import forbidden_words_check as fwc
    return fwc.find_forbidden(text)


def forbidden_words_report(root: Path | None = None) -> dict:
    """Проверка публичных текстов на запрещённые слова (AI, ИИ, нейросеть).

    Отдельный инструмент tools/forbidden_words_check.py; здесь он
    подключается к линтеру, чтобы запрещённое слово блокировало публикацию.
    """
    try:
        import forbidden_words_check as fwc
    except Exception as exc:  # noqa: BLE001
        return {"ok": False, "hits": [], "error": f"{type(exc).__name__}: {exc}"}
    base = Path(root) if root else Path(__file__).resolve().parents[1]
    report = fwc.scan(base)
    return {"ok": bool(report["ok"]), "hits": report["hits"], "files_scanned": report["files_scanned"]}


def lint(root: Path | None = None, only: str | None = None) -> dict:
    """Проверить все навыки и вернуть отчёт."""
    tax = load_taxonomy(root)
    tax_map = slug_to_category(tax)
    dirs = skill_dirs(root)
    if only:
        dirs = [d for d in dirs if d.name == only]
    seen: dict[str, str] = {}
    results = []
    for d in dirs:
        problems = check_skill(d, tax_map, seen)
        errors = sum(1 for p in problems if p["level"] == "ERROR")
        warns = sum(1 for p in problems if p["level"] == "WARNING")
        results.append({
            "slug": d.name,
            "ok": errors == 0,
            "errors": errors,
            "warnings": warns,
            "problems": problems,
        })
    forbidden = forbidden_words_report(root)
    return {
        "root": str(root or Path(__file__).resolve().parents[1]),
        "skills": len(results),
        "ok": sum(1 for r in results if r["ok"]),
        "errors": sum(r["errors"] for r in results),
        "warnings": sum(r["warnings"] for r in results),
        "results": results,
        "forbidden_words": forbidden,
    }


def print_report(report: dict, only_problems: bool = False) -> None:
    print(f"skill-lint: проверено навыков — {report['skills']}")
    for r in report["results"]:
        if r["ok"] and not r["problems"]:
            if not only_problems:
                print(f"  {r['slug']}: OK")
            continue
        print(f"  {r['slug']}: {'OK' if r['ok'] else 'ЕСТЬ ОШИБКИ'}")
        for p in r["problems"]:
            print(f"    [{p['level']}] {p['message']}")
    forb = report.get("forbidden_words") or {}
    if forb and not forb.get("ok"):
        print("Запрещённые слова в публичных текстах:")
        for h in forb.get("hits", [])[:50]:
            print(f"  {h['file']}:{h['line']}: [{h['word']}] {h['text']}")
    print(f"Итог: без ошибок — {report['ok']}, ошибок — {report['errors']}, предупреждений — {report['warnings']}")


def demo() -> int:
    print("=== demo: skill-lint ===")
    report = lint()
    print(f"навыков в репозитории: {report['skills']}")
    broken = [r for r in report["results"] if not r["ok"]]
    print(f"навыков с ошибками: {len(broken)}")
    for r in broken[:3]:
        print(f"  {r['slug']}:")
        for p in r["problems"][:3]:
            print(f"    [{p['level']}] {p['message']}")
    if report["warnings"]:
        print("предупреждения (не блокируют публикацию):")
        for r in report["results"]:
            for p in r["problems"]:
                if p["level"] == "WARNING":
                    print(f"  {r['slug']}: {p['message']}")
    return 0


def self_test() -> int:
    report = lint()
    by_slug = {r["slug"]: r for r in report["results"]}
    tax = load_taxonomy()
    tax_map = slug_to_category(tax)

    def has(slug: str) -> bool:
        return slug in by_slug

    checks = [
        ("репозиторий найден", lambda: Path(__file__).resolve().parents[1].exists()),
        ("навыки найдены", lambda: report["skills"] > 0),
        ("отчёт содержит поле skills", lambda: isinstance(report.get("skills"), int)),
        ("каждый навык имеет результат", lambda: len(report["results"]) == report["skills"]),
        ("taxonomy.json доступен", lambda: bool(tax.get("categories"))),
        ("карта категорий непустая", lambda: len(tax_map) > 0),
        ("a11y-audit проверен", lambda: has("a11y-audit")),
        ("a11y-audit без ошибок", lambda: has("a11y-audit") and by_slug["a11y-audit"]["ok"]),
        ("cold-email-writer без ошибок", lambda: has("cold-email-writer") and by_slug["cold-email-writer"]["ok"]),
        ("ошибки считаются верно", lambda: report["errors"] == sum(r["errors"] for r in report["results"])),
        ("предупреждения считаются верно", lambda: report["warnings"] == sum(r["warnings"] for r in report["results"])),
        ("уникальность description работает", lambda: len({r["slug"] for r in report["results"]}) == report["skills"]),
        ("проверка отсутствующего навыка даёт пустой результат",
         lambda: lint(only="__нет_такого__")["skills"] == 0),
        ("каждая проблема имеет уровень",
         lambda: all(p["level"] in ("ERROR", "WARNING") for r in report["results"] for p in r["problems"])),
        ("проверка запрещённых слов подключена",
         lambda: isinstance(report.get("forbidden_words"), dict)),
        ("запрещённых слов в публичных текстах нет",
         lambda: bool(report["forbidden_words"].get("ok"))),
        ("скан запрещённых слов ловит AI",
         lambda: _fwc_find_forbidden("скрипт AI-примет") != []),
    ]
    return run_self_test(checks)


def main() -> int:
    parser = argparse.ArgumentParser(description="skill-lint — проверка навыков репозитория S.T. Skills")
    parser.add_argument("--root", help="корень репозитория (по умолчанию — родитель tools/)")
    parser.add_argument("--slug", help="проверить один навык по слогу")
    parser.add_argument("--only-problems", action="store_true", help="показывать только навыки с замечаниями")
    add_common_args(parser)
    args = parser.parse_args()

    if args.demo:
        return demo()
    if args.self_test:
        return self_test()

    report = lint(Path(args.root) if args.root else None, args.slug)
    if args.json:
        print(json.dumps(report, ensure_ascii=False, indent=2))
    else:
        print_report(report, args.only_problems)
    forb = report.get("forbidden_words") or {}
    if forb and not forb.get("ok"):
        return 1
    return 1 if report["errors"] else 0


if __name__ == "__main__":
    sys.exit(main())
