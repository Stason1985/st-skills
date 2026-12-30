#!/usr/bin/env python3
"""Общие помощники для служебных инструментов репозитория S.T. Skills.

Только стандартная библиотека Python 3.12, без сети и без API-ключей.
Пути считаются от расположения файла, поэтому любой инструмент запускается
из любого каталога и работает с копией репозитория «как есть».
"""
from __future__ import annotations

import json
import re
import sys
from pathlib import Path

TOOLS_DIR = Path(__file__).resolve().parent
ROOT = TOOLS_DIR.parent
SKILLS_DIR = ROOT / "skills"
RECIPES_DIR = ROOT / "recipes"
CATALOG_PATH = ROOT / "catalog.json"
REPORT_PATH = ROOT / "tests" / "eval-report.json"
GOLDEN_DIR = ROOT / "tests" / "golden"
CHANGELOG_PATH = ROOT / "CHANGELOG.md"
LICENSE_PATH = ROOT / "LICENSE"
MARKETPLACE_DIR = ROOT / "marketplace"
FEEDBACK_PATH = ROOT / "feedback" / "feedback.jsonl"
DIST_DIR = ROOT / "dist"

sys.dont_write_bytecode = True
sys.path.insert(0, str(TOOLS_DIR))
import _mini_yaml as mini_yaml  # noqa: E402  (мини-парсер YAML репозитория)

# Обязательные разделы README навыка
README_SECTIONS = (
    "Демо",
    "Когда НЕ использовать",
    "Входы и выходы",
    "Ограничения",
    "Безопасность",
    "Eval",
    "Лицензия",
)

# Обязательные файлы навыка
REQUIRED_FILES = (
    "SKILL.md",
    "SKILL.en.md",
    "README.md",
    "skill.yaml",
    "manifest.yaml",
    "adapter.py",
    "examples/demo.md",
    "evals/smoke.yaml",
)

# Обязательные поля manifest.yaml
REQUIRED_MANIFEST_FIELDS = (
    "name",
    "slug",
    "version",
    "category",
    "description",
    "inputs",
    "outputs",
    "tools",
    "permissions",
    "examples",
    "evals",
    "license",
    "tags",
)


def load_yaml(path) -> dict:
    """Разобрать YAML-файл репозитория (пустой словарь при ошибке)."""
    try:
        data = mini_yaml.load_path(Path(path))
    except Exception:
        return {}
    return data if isinstance(data, dict) else {}


def frontmatter(text: str) -> dict:
    """Достать простой frontmatter (``--- ... ---``) в виде словаря."""
    if not text.startswith("---"):
        return {}
    parts = text.split("---", 2)
    if len(parts) < 3:
        return {}
    out: dict[str, str] = {}
    for line in parts[1].splitlines():
        line = line.strip()
        if not line or line.startswith("#") or ":" not in line:
            continue
        key, _, value = line.partition(":")
        value = value.strip()
        if len(value) >= 2 and value[0] == value[-1] and value[0] in "\"'":
            value = value[1:-1]
        out[key.strip()] = value
    return out


def skill_dirs(root: Path | None = None) -> list[Path]:
    """Каталоги навыков (только те, где есть skill.yaml).

    ``root`` может быть корнем репозитория или самим каталогом skills/.
    """
    base = Path(root) if root else SKILLS_DIR
    if (base / "skills").is_dir():
        base = base / "skills"
    if not base.exists():
        return []
    return sorted(d for d in base.iterdir() if d.is_dir() and (d / "skill.yaml").exists())


def load_catalog(path: Path | None = None) -> dict:
    p = Path(path) if path else CATALOG_PATH
    try:
        return json.loads(p.read_text(encoding="utf-8"))
    except Exception:
        return {"skills": []}


def taxonomy_path(root: Path | None = None) -> Path | None:
    """Найти taxonomy.json: сначала в репозитории, затем в platform рядом."""
    candidates = []
    if root:
        candidates.append(Path(root) / "taxonomy.json")
    candidates.append(ROOT / "taxonomy.json")
    candidates.append(ROOT.parent / "platform" / "taxonomy.json")
    for c in candidates:
        if c.exists():
            return c
    return None


def load_taxonomy(root: Path | None = None) -> dict:
    p = taxonomy_path(root)
    if not p:
        return {"categories": {}, "subgroups": {}}
    try:
        return json.loads(p.read_text(encoding="utf-8"))
    except Exception:
        return {"categories": {}, "subgroups": {}}


def slug_to_category(tax: dict) -> dict[str, str]:
    """Плоская карта «слаг → категория» из taxonomy.json."""
    out: dict[str, str] = {}
    for cat, slugs in (tax.get("categories") or {}).items():
        for slug in slugs or []:
            out[slug] = cat
    return out


def eval_report(path: Path | None = None) -> dict:
    p = Path(path) if path else REPORT_PATH
    try:
        return json.loads(p.read_text(encoding="utf-8"))
    except Exception:
        return {"results": []}


def eval_scores(report: dict | None = None) -> dict[str, int]:
    rep = report if report is not None else eval_report()
    return {r["skill"]: int(r.get("score", 0)) for r in rep.get("results", []) if r.get("skill")}


def read_text(path) -> str:
    try:
        return Path(path).read_text(encoding="utf-8")
    except Exception:
        return ""


def iter_code_files(base: Path):
    """Файлы навыка, которые попадают в пакет (без __pycache__ и .pyc)."""
    for p in sorted(Path(base).rglob("*")):
        if not p.is_file():
            continue
        if "__pycache__" in p.parts:
            continue
        if p.suffix == ".pyc":
            continue
        if p.name == ".DS_Store":
            continue
        yield p


def add_common_args(parser, with_json: bool = True) -> None:
    parser.add_argument("--demo", action="store_true", help="быстрый пример работы инструмента")
    parser.add_argument("--self-test", action="store_true", help="самопроверка инструмента (не меньше 10 проверок)")
    if with_json:
        parser.add_argument("--json", action="store_true", help="вывести результат в JSON")


def run_self_test(checks) -> int:
    """Выполнить список (имя, функция) самопроверок и напечатать итог."""
    passed = 0
    for item in checks:
        name, fn = item[0], item[1]
        try:
            ok = bool(fn())
        except Exception as exc:  # noqa: BLE001
            ok = False
            name = f"{name} ({type(exc).__name__}: {exc})"
        print(("OK   " if ok else "FAIL ") + name)
        passed += int(ok)
    print(f"самопроверка: {passed}/{len(checks)}")
    return 0 if passed == len(checks) else 1


def normalize_text(text: str) -> str:
    """Нормализация для поиска: нижний регистр, «ё» → «е», схлопнутые пробелы."""
    return re.sub(r"\s+", " ", (text or "").lower().replace("ё", "е")).strip()


RU_SUFFIXES = (
    "иями", "ями", "ами", "ого", "его", "ому", "ему", "ых", "их", "ой", "ей",
    "ый", "ий", "ая", "яя", "ое", "ее", "ые", "ие", "ам", "ям", "ах", "ях",
    "ом", "ем", "ов", "ев", "ью", "ия", "ие", "ть", "еть", "ить", "ать",
    "ять", "ует", "уют", "ают", "ят", "ла", "ло", "ли", "на", "но", "ну",
    "ов", "ей", "ий", "ов",
)


def stem(word: str) -> str:
    """Грубый стем: снимает частые русские окончания (для поиска по морфемам)."""
    w = normalize_text(word)
    for suf in RU_SUFFIXES:
        if len(w) - len(suf) >= 4 and w.endswith(suf):
            return w[: -len(suf)]
    return w


def tokens(text: str) -> list[str]:
    """Слова текста в нижнем регистре, длиннее двух символов."""
    return [t for t in re.findall(r"[0-9a-zA-Zа-яА-ЯёЁ_]+", normalize_text(text)) if len(t) > 2]
