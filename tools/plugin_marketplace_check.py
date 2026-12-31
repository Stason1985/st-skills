#!/usr/bin/env python3
"""Проверка манифестов плагина Claude Code и маркетплейса S.T. Skills.

Проверяет файлы ``.claude-plugin/marketplace.json`` и ``.claude-plugin/plugin.json``
по правилам документации Claude Code (plugin-marketplaces, plugins/create,
plugins/manifest-reference, plugins/marketplace-reference):

* обязательные ключи маркетплейса (``name``, ``owner``, ``plugins``) и записи
  плагина (``name``, ``source``);
* совпадение имени манифеста плагина с именем записи в маркетплейсе;
* корректность и существование пути-источника;
* наличие ``SKILL.md`` и frontmatter (``name``, ``description``, ``license``)
  у каждого навыка;
* уникальность имён навыков и уникальность описаний;
* отсутствие в публичных текстах манифестов слов «AI», «ИИ», «нейросеть».

Только стандартная библиотека Python 3.12, без сети и без API-ключей.
"""
from __future__ import annotations

import argparse
import json
import re
import sys
from pathlib import Path

TOOLS_DIR = Path(__file__).resolve().parent
ROOT = TOOLS_DIR.parent
sys.dont_write_bytecode = True
sys.path.insert(0, str(TOOLS_DIR))

import _stkit as kit  # noqa: E402

MARKETPLACE_FILE = ROOT / ".claude-plugin" / "marketplace.json"
PLUGIN_MANIFEST = ROOT / ".claude-plugin" / "plugin.json"

# Имена, зарезервированные за официальными маркетплейсами Anthropic.
RESERVED_MARKETPLACE_NAMES = frozenset({
    "claude-code-marketplace", "claude-code-plugins", "claude-plugins-official",
    "anthropic-marketplace", "anthropic-plugins", "agent-skills",
    "anthropic-agent-skills", "life-sciences", "knowledge-work-plugins",
    "claude-for-legal", "claude-for-financial-services",
    "financial-services-plugins", "first-party-plugins", "claude-tag-plugins",
    "claude-community", "claude-plugins-community", "healthcare",
    "anthropic-plugin-directory", "claude-plugin-directory",
})

# Слова, которые нельзя использовать в публичных текстах манифестов.
BANNED_WORDS = ("ИИ", "нейросет", "нейросеть")
BANNED_AI = re.compile(r"\bAI\b")

NAME_RE = re.compile(r"^[A-Za-z0-9][A-Za-z0-9._-]*$")
VERSION_RE = re.compile(r"^\d+\.\d+\.\d+$")


def _load_json(path: Path) -> tuple[dict | None, str | None]:
    try:
        return json.loads(path.read_text(encoding="utf-8")), None
    except FileNotFoundError:
        return None, f"файл не найден: {path.relative_to(ROOT)}"
    except json.JSONDecodeError as exc:
        return None, f"некорректный JSON: {exc}"


def _banned_in(text: str) -> list[str]:
    hits = [w for w in BANNED_WORDS if w.lower() in (text or "").lower()]
    if BANNED_AI.search(text or ""):
        hits.append("AI")
    return hits


def marketplace_root() -> Path:
    """Корень маркетплейса: каталог, в котором лежит ``.claude-plugin/``."""
    return ROOT


def skill_dirs() -> list[Path]:
    return kit.skill_dirs(ROOT)


def check_marketplace_file() -> list[str]:
    """Обязательные ключи и правила маркетплейса."""
    data, err = _load_json(MARKETPLACE_FILE)
    if err:
        return [f"marketplace.json: {err}"]
    problems: list[str] = []
    for key in ("name", "owner", "plugins"):
        if key not in data:
            problems.append(f"marketplace.json: нет обязательного ключа «{key}»")
    name = str(data.get("name", ""))
    if name and name in RESERVED_MARKETPLACE_NAMES:
        problems.append(f"marketplace.json: имя «{name}» зарезервировано")
    if name and not NAME_RE.match(name):
        problems.append(f"marketplace.json: некорректное имя маркетплейса «{name}»")
    owner = data.get("owner") or {}
    if not isinstance(owner, dict):
        problems.append("marketplace.json: «owner» должен быть объектом")
    else:
        for key in ("name", "url"):
            if not owner.get(key):
                problems.append(f"marketplace.json: в «owner» нет поля «{key}»")
    plugins = data.get("plugins")
    if not isinstance(plugins, list) or not plugins:
        problems.append("marketplace.json: «plugins» должен быть непустым списком")
        return problems
    seen: set[str] = set()
    for i, entry in enumerate(plugins):
        tag = f"plugins[{i}]"
        if not isinstance(entry, dict):
            problems.append(f"{tag}: запись должна быть объектом")
            continue
        if not entry.get("name"):
            problems.append(f"{tag}: нет обязательного поля «name»")
        if not entry.get("source"):
            problems.append(f"{tag}: нет обязательного поля «source»")
        if entry.get("name") in seen:
            problems.append(f"{tag}: дубликат имени плагина «{entry.get('name')}»")
        seen.add(str(entry.get("name")))
        problems.extend(_check_source(entry, tag))
    return problems


def _check_source(entry: dict, tag: str) -> list[str]:
    source = entry.get("source")
    if not isinstance(source, str):
        return []
    problems: list[str] = []
    if source.startswith("./") or source == ".":
        if ".." in source:
            problems.append(f"{tag}: путь источника содержит «..»: {source}")
        if "\\" in source[2:]:
            problems.append(f"{tag}: в пути источника нельзя использовать «\\»: {source}")
        target = (marketplace_root() / source[2:] if len(source) > 2 else marketplace_root())
        if not target.exists():
            problems.append(f"{tag}: путь источника не существует: {source}")
    elif not re.match(r"^(https?://|git@|github:|npm:|command:)", source):
        problems.append(f"{tag}: неизвестный тип источника: {source}")
    return problems


def check_plugin_manifest() -> list[str]:
    """Манифест плагина: обязательные поля и совпадение имён."""
    data, err = _load_json(PLUGIN_MANIFEST)
    if err:
        return [f"plugin.json: {err}"]
    problems: list[str] = []
    name = str(data.get("name", ""))
    if not name:
        problems.append("plugin.json: нет обязательного поля «name»")
    elif not NAME_RE.match(name):
        problems.append(f"plugin.json: некорректное имя плагина «{name}»")
    if not data.get("description"):
        problems.append("plugin.json: нет поля «description»")
    version = str(data.get("version", ""))
    if version and not VERSION_RE.match(version):
        problems.append(f"plugin.json: некорректная версия «{version}»")
    author = data.get("author")
    if isinstance(author, dict) and not author.get("name"):
        problems.append("plugin.json: в «author» нет поля «name»")

    market, merr = _load_json(MARKETPLACE_FILE)
    if merr is None and market:
        entry_names = [e.get("name") for e in market.get("plugins", []) if isinstance(e, dict)]
        if entry_names and name and name not in entry_names:
            problems.append(
                f"plugin.json: имя «{name}» не совпадает ни с одной записью маркетплейса"
            )
    return problems


def check_versions_aligned() -> list[str]:
    """Версия манифестов должна совпадать с версией репозитория."""
    package = kit.load_catalog  # noqa: F841  (не используется, только для единого стиля)
    pkg_path = ROOT / "package.json"
    problems: list[str] = []
    repo_version = ""
    if pkg_path.exists():
        try:
            repo_version = str(json.loads(pkg_path.read_text(encoding="utf-8")).get("version", ""))
        except json.JSONDecodeError:
            repo_version = ""
    for path, label in ((PLUGIN_MANIFEST, "plugin.json"), (MARKETPLACE_FILE, "marketplace.json")):
        data, err = _load_json(path)
        if err or not data:
            continue
        versions = {str(data.get("version", ""))}
        for entry in data.get("plugins", []) or []:
            if isinstance(entry, dict):
                versions.add(str(entry.get("version", "")))
        for version in versions:
            if version and repo_version and version != repo_version:
                problems.append(
                    f"{label}: версия «{version}» не совпадает с версией репозитория «{repo_version}»"
                )
    return problems


def check_skills_paths() -> list[str]:
    """Пути навыков из манифеста должны существовать и содержать SKILL.md."""
    data, err = _load_json(PLUGIN_MANIFEST)
    if err:
        return [f"plugin.json: {err}"]
    problems: list[str] = []
    listed = data.get("skills")
    if listed is None:
        return []
    if isinstance(listed, str):
        listed = [listed]
    if not isinstance(listed, list):
        return ["plugin.json: «skills» должен быть строкой или списком"]
    for item in listed:
        if not isinstance(item, str):
            problems.append(f"plugin.json: «skills» содержит не строку: {item!r}")
            continue
        if ".." in item:
            problems.append(f"plugin.json: путь навыка содержит «..»: {item}")
            continue
        rel = item[2:] if item.startswith("./") else item
        path = ROOT / rel
        if not path.is_dir():
            problems.append(f"plugin.json: каталог навыка не найден: {item}")
        elif not (path / "SKILL.md").is_file():
            problems.append(f"plugin.json: в каталоге навыка нет SKILL.md: {item}")
    return problems


def check_all_skills_listed() -> list[str]:
    """Каждый навык репозитория должен быть указан в манифесте."""
    data, err = _load_json(PLUGIN_MANIFEST)
    if err:
        return [f"plugin.json: {err}"]
    listed = data.get("skills")
    if listed is None:
        return []
    if isinstance(listed, str):
        listed = [listed]
    names = {str(i).split("/")[-1] for i in listed if isinstance(i, str)}
    problems: list[str] = []
    for directory in skill_dirs():
        if directory.name not in names:
            problems.append(f"plugin.json: навык «{directory.name}» не указан в списке")
    return problems


def check_skill_frontmatter() -> list[str]:
    """У каждого навыка: SKILL.md, frontmatter name/description/license."""
    problems: list[str] = []
    for directory in skill_dirs():
        skill_md = directory / "SKILL.md"
        if not skill_md.is_file():
            problems.append(f"{directory.name}: нет SKILL.md")
            continue
        fm = kit.frontmatter(kit.read_text(skill_md))
        if not fm:
            problems.append(f"{directory.name}: в SKILL.md нет frontmatter")
            continue
        if not fm.get("name"):
            problems.append(f"{directory.name}: во frontmatter нет «name»")
        elif fm.get("name") != directory.name:
            problems.append(
                f"{directory.name}: имя во frontmatter «{fm.get('name')}» не совпадает с папкой"
            )
        if not fm.get("description"):
            problems.append(f"{directory.name}: во frontmatter нет «description»")
        elif len(fm.get("description", "")) > 1024:
            problems.append(f"{directory.name}: описание длиннее 1024 символов")
    return problems


def check_unique_names() -> list[str]:
    """Имена навыков должны быть уникальны."""
    seen: dict[str, str] = {}
    problems: list[str] = []
    for directory in skill_dirs():
        fm = kit.frontmatter(kit.read_text(directory / "SKILL.md"))
        name = fm.get("name")
        if not name:
            continue
        if name in seen:
            problems.append(f"дубликат имени навыка «{name}»: {seen[name]} и {directory.name}")
        seen[name] = directory.name
    return problems


def check_unique_descriptions() -> list[str]:
    """Описания навыков не должны повторяться."""
    seen: dict[str, str] = {}
    problems: list[str] = []
    for directory in skill_dirs():
        fm = kit.frontmatter(kit.read_text(directory / "SKILL.md"))
        description = (fm.get("description") or "").strip()
        if not description:
            continue
        if description in seen:
            problems.append(f"дубликат описания: {seen[description]} и {directory.name}")
        seen[description] = directory.name
    return problems


def check_missing_license() -> list[str]:
    """Отсутствие ``license`` — предупреждение (рекомендация, не ошибка)."""
    missing: list[str] = []
    for directory in skill_dirs():
        fm = kit.frontmatter(kit.read_text(directory / "SKILL.md"))
        if fm and not fm.get("license"):
            missing.append(directory.name)
    return missing


def check_banned_words() -> list[str]:
    """В публичных текстах манифестов не должно быть «AI», «ИИ», «нейросеть»."""
    problems: list[str] = []
    for path, label in ((PLUGIN_MANIFEST, "plugin.json"), (MARKETPLACE_FILE, "marketplace.json")):
        data, err = _load_json(path)
        if err or not data:
            continue
        texts = [("description", str(data.get("description", "")))]
        keywords = data.get("keywords")
        if isinstance(keywords, list):
            texts.append(("keywords", " ".join(str(k) for k in keywords)))
        for entry in data.get("plugins", []) or []:
            if isinstance(entry, dict):
                texts.append(("plugins[].description", str(entry.get("description", ""))))
                ekw = entry.get("keywords")
                if isinstance(ekw, list):
                    texts.append(("plugins[].keywords", " ".join(str(k) for k in ekw)))
        for field, text in texts:
            hits = _banned_in(text)
            if hits:
                problems.append(f"{label}: в поле «{field}» есть запрещённые слова: {', '.join(hits)}")
    return problems


CHECKS = (
    ("marketplace.json: обязательные ключи", check_marketplace_file),
    ("plugin.json: обязательные поля", check_plugin_manifest),
    ("версии манифестов и репозитория совпадают", check_versions_aligned),
    ("пути навыков существуют", check_skills_paths),
    ("все навыки перечислены", check_all_skills_listed),
    ("frontmatter навыков", check_skill_frontmatter),
    ("имена навыков уникальны", check_unique_names),
    ("описания навыков уникальны", check_unique_descriptions),
    ("в манифестах нет запрещённых слов", check_banned_words),
)


def collect() -> tuple[list[str], list[str]]:
    errors: list[str] = []
    for _, fn in CHECKS:
        errors.extend(fn())
    warnings = []
    missing = check_missing_license()
    if missing:
        warnings.append(
            "во frontmatter нет поля «license» у навыков: " + ", ".join(sorted(missing))
        )
    return errors, warnings


def _demo() -> int:
    """Показать пример: разбор манифеста и сводка проверок."""
    data, err = _load_json(MARKETPLACE_FILE)
    if err:
        print(f"marketplace.json: {err}")
        return 1
    print(f"маркетплейс: {data.get('name')} (владелец: {(data.get('owner') or {}).get('name')})")
    for entry in data.get("plugins", []):
        print(f"плагин: {entry.get('name')} — источник: {entry.get('source')}, версия: {entry.get('version')}")
    manifest, err = _load_json(PLUGIN_MANIFEST)
    if err:
        print(f"plugin.json: {err}")
        return 1
    skills = manifest.get("skills") or []
    print(f"навыков в манифесте: {len(skills)}")
    print(f"навыков на диске: {len(skill_dirs())}")
    errors, warnings = collect()
    print(f"ошибок: {len(errors)}, предупреждений: {len(warnings)}")
    for problem in errors:
        print("  ERROR " + problem)
    for problem in warnings:
        print("  WARN  " + problem)
    return 1 if errors else 0


def main(argv: list[str] | None = None) -> int:
    parser = argparse.ArgumentParser(
        description="Проверка манифестов плагина Claude Code и маркетплейса S.T. Skills.",
    )
    kit.add_common_args(parser)
    args = parser.parse_args(argv)

    if args.demo:
        return _demo()

    if args.self_test:
        return kit.run_self_test([
            ("marketplace.json читается", lambda: _load_json(MARKETPLACE_FILE)[0] is not None),
            ("plugin.json читается", lambda: _load_json(PLUGIN_MANIFEST)[0] is not None),
            ("в маркетплейсе есть name, owner, plugins", lambda: not check_marketplace_file()),
            ("у манифеста есть name", lambda: not check_plugin_manifest()),
            ("версии совпадают", lambda: not check_versions_aligned()),
            ("пути навыков существуют", lambda: not check_skills_paths()),
            ("все навыки перечислены", lambda: not check_all_skills_listed()),
            ("у навыков есть frontmatter", lambda: not check_skill_frontmatter()),
            ("имена навыков уникальны", lambda: not check_unique_names()),
            ("описания уникальны", lambda: not check_unique_descriptions()),
            ("нет запрещённых слов", lambda: not check_banned_words()),
            ("навыков не меньше 80", lambda: len(skill_dirs()) >= 80),
            ("запрещённое слово находится поиском", lambda: _banned_in("работа с ИИ") == ["ИИ"]),
            ("латинское AI находится поиском", lambda: _banned_in("AI only") == ["AI"]),
            ("чистое описание проходит", lambda: _banned_in("детерминированные навыки") == []),
            ("имя навыка совпадает с папкой", lambda: all(
                kit.frontmatter(kit.read_text(d / "SKILL.md")).get("name") == d.name
                for d in skill_dirs()
            )),
        ])

    errors, warnings = collect()
    if args.json:
        print(json.dumps(
            {"errors": errors, "warnings": warnings, "ok": not errors},
            ensure_ascii=False, indent=2,
        ))
    else:
        for problem in errors:
            print("ERROR " + problem)
        for problem in warnings:
            print("WARN  " + problem)
        print(f"проверок пройдено, ошибок: {len(errors)}, предупреждений: {len(warnings)}")
    return 1 if errors else 0


if __name__ == "__main__":
    raise SystemExit(main())
