#!/usr/bin/env python3
"""Проверка манифестов агентских клиентов: Codex, Gemini CLI, OpenClaw.

Проверяет файлы манифестов и слоя совместимости репозитория S.T. Skills:

* ``plugin.json`` — портативный манифест (схема agent-plugins.org 1.0.0);
* ``.codex-plugin/plugin.json`` — совместимый манифест Codex;
* ``gemini-extension.json`` — манифест расширения Gemini CLI;
* ``AGENTS.md`` — контекстный файл, на который ссылается расширение;
* ``.agents/plugins/marketplace.json`` — маркетплейс Codex;
* ``.agents/skills.json`` — индекс слоя навыков, который читают Codex и OpenClaw;
* ``tools/agent_link.py`` — материализация слоя из обычных файлов.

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

PORTABLE_PLUGIN = ROOT / "plugin.json"
CODEX_PLUGIN = ROOT / ".codex-plugin" / "plugin.json"
GEMINI_PLUGIN = ROOT / "gemini-extension.json"
AGENTS_MD = ROOT / "AGENTS.md"
CODEX_MARKETPLACE = ROOT / ".agents" / "plugins" / "marketplace.json"
AGENTS_SKILLS = ROOT / ".agents" / "skills"
AGENTS_INDEX = ROOT / ".agents" / "skills.json"
AGENT_LINK = ROOT / "tools" / "agent_link.py"
PACKAGE_JSON = ROOT / "package.json"
SERVER_JSON = ROOT / "server.json"

PORTABLE_SCHEMA = "https://agent-plugins.org/schemas/1.0.0/plugin.schema.json"

BANNED_WORDS = ("ИИ", "нейросет", "нейросеть")
# Запрещённые слова ищем как отдельные слова, а не как подстроку:
# иначе «копии» или «многие» дают ложное срабатывание.
BANNED_CYRILLIC = re.compile(r"(?<!\w)(ИИ|нейросет\w*)(?!\w)", re.IGNORECASE)
BANNED_AI = re.compile(r"\bAI\b")
NAME_RE = re.compile(r"^[a-z0-9][a-z0-9-]*$")
VERSION_RE = re.compile(r"^\d+\.\d+\.\d+$")

# Публичные тексты, в которых запрещены слова из BANNED_WORDS.
PUBLIC_TEXTS = (
    PORTABLE_PLUGIN,
    CODEX_PLUGIN,
    GEMINI_PLUGIN,
    CODEX_MARKETPLACE,
    ROOT / ".claude-plugin" / "plugin.json",
    ROOT / ".claude-plugin" / "marketplace.json",
    ROOT / ".cursor-plugin" / "plugin.json",
    ROOT / "README.md",
    ROOT / "README.en.md",
    ROOT / "AWESOME-LIST-ENTRY.md",
    ROOT / "docs" / "codex-gemini-install.md",
    AGENTS_MD,
)


def _load(path: Path) -> tuple[dict | None, str | None]:
    try:
        return json.loads(path.read_text(encoding="utf-8")), None
    except FileNotFoundError:
        return None, f"файл не найден: {path.relative_to(ROOT)}"
    except json.JSONDecodeError as exc:
        return None, f"некорректный JSON: {exc}"


def repo_version() -> str:
    data, _ = _load(PACKAGE_JSON)
    return str((data or {}).get("version", ""))


def _banned(text: str) -> list[str]:
    hits = []
    if BANNED_CYRILLIC.search(text or ""):
        hits.append("ИИ")
    if BANNED_AI.search(text or ""):
        hits.append("AI")
    return hits


def check_portable_manifest() -> list[str]:
    """Корневой портативный манифест плагина."""
    data, err = _load(PORTABLE_PLUGIN)
    if err:
        return [f"plugin.json: {err}"]
    problems: list[str] = []
    if str(data.get("$schema", "")) != PORTABLE_SCHEMA:
        problems.append("plugin.json: нет схемы agent-plugins.org 1.0.0")
    name = str(data.get("name", ""))
    if not name:
        problems.append("plugin.json: нет обязательного поля «name»")
    elif not NAME_RE.match(name):
        problems.append(f"plugin.json: некорректное имя «{name}»")
    if not data.get("description"):
        problems.append("plugin.json: нет поля «description»")
    version = str(data.get("version", ""))
    if not VERSION_RE.match(version):
        problems.append(f"plugin.json: некорректная версия «{version}»")
    if not data.get("author"):
        problems.append("plugin.json: нет поля «author»")
    if not data.get("homepage"):
        problems.append("plugin.json: нет поля «homepage»")
    if not data.get("repository"):
        problems.append("plugin.json: нет поля «repository»")
    if not data.get("license"):
        problems.append("plugin.json: нет поля «license»")
    prompts = data.get("suggestedPrompts")
    if not isinstance(prompts, list) or len(prompts) < 2:
        problems.append("plugin.json: «suggestedPrompts» должен быть списком из нескольких подсказок")
    return problems


def check_codex_manifest() -> list[str]:
    """Совместимый манифест Codex."""
    data, err = _load(CODEX_PLUGIN)
    if err:
        return [f".codex-plugin/plugin.json: {err}"]
    problems: list[str] = []
    if not data.get("name"):
        problems.append(".codex-plugin/plugin.json: нет обязательного поля «name»")
    if not data.get("description"):
        problems.append(".codex-plugin/plugin.json: нет поля «description»")
    version = str(data.get("version", ""))
    if not VERSION_RE.match(version):
        problems.append(f".codex-plugin/plugin.json: некорректная версия «{version}»")
    skills = data.get("skills")
    if skills != "./skills/":
        problems.append(".codex-plugin/plugin.json: поле «skills» должно быть «./skills/»")
    prompts = data.get("suggestedPrompts")
    if not isinstance(prompts, list) or len(prompts) < 2:
        problems.append(".codex-plugin/plugin.json: нет «suggestedPrompts»")
    else:
        joined = " ".join(str(p) for p in prompts)
        if not re.search(r"[А-Яа-яЁё]", joined):
            problems.append(".codex-plugin/plugin.json: «suggestedPrompts» без русских подсказок")
        if not re.search(r"[A-Za-z]", joined):
            problems.append(".codex-plugin/plugin.json: «suggestedPrompts» без английских подсказок")
    return problems


def check_gemini_manifest() -> list[str]:
    """Манифест расширения Gemini CLI."""
    data, err = _load(GEMINI_PLUGIN)
    if err:
        return [f"gemini-extension.json: {err}"]
    problems: list[str] = []
    name = str(data.get("name", ""))
    if not name:
        problems.append("gemini-extension.json: нет обязательного поля «name»")
    elif not NAME_RE.match(name):
        problems.append(f"gemini-extension.json: некорректное имя «{name}»")
    version = str(data.get("version", ""))
    if not VERSION_RE.match(version):
        problems.append(f"gemini-extension.json: некорректная версия «{version}»")
    if not data.get("description"):
        problems.append("gemini-extension.json: нет поля «description»")
    context = str(data.get("contextFileName", ""))
    if not context:
        problems.append("gemini-extension.json: нет поля «contextFileName»")
    elif not (ROOT / context).exists():
        problems.append(f"gemini-extension.json: файл контекста «{context}» не найден")
    return problems


def check_agents_md() -> list[str]:
    """Контекстный файл AGENTS.md."""
    if not AGENTS_MD.exists():
        return [f"файл не найден: {AGENTS_MD.relative_to(ROOT)}"]
    text = AGENTS_MD.read_text(encoding="utf-8")
    problems: list[str] = []
    if not text.strip():
        problems.append("AGENTS.md: файл пуст")
    if "skills/" not in text:
        problems.append("AGENTS.md: нет упоминания каталога навыков")
    return problems


def check_codex_marketplace() -> list[str]:
    """Маркетплейс Codex в .agents/plugins/marketplace.json."""
    data, err = _load(CODEX_MARKETPLACE)
    if err:
        return [f".agents/plugins/marketplace.json: {err}"]
    problems: list[str] = []
    if not data.get("name"):
        problems.append(".agents/plugins/marketplace.json: нет обязательного поля «name»")
    plugins = data.get("plugins")
    if not isinstance(plugins, list) or not plugins:
        problems.append(".agents/plugins/marketplace.json: «plugins» должен быть непустым списком")
        return problems
    for i, entry in enumerate(plugins):
        tag = f"plugins[{i}]"
        if not isinstance(entry, dict):
            problems.append(f"{tag}: запись должна быть объектом")
            continue
        if not entry.get("name"):
            problems.append(f"{tag}: нет поля «name»")
        if not entry.get("description"):
            problems.append(f"{tag}: нет поля «description»")
        policy = entry.get("policy") or {}
        for key in ("installation", "authentication"):
            if key not in policy:
                problems.append(f"{tag}: в «policy» нет поля «{key}»")
        if not entry.get("category"):
            problems.append(f"{tag}: нет поля «category»")
        source = entry.get("source")
        if isinstance(source, dict):
            kind = str(source.get("source", ""))
            if kind not in ("local", "url", "git-subdir", "npm"):
                problems.append(f"{tag}: неизвестный тип источника «{kind}»")
            if kind == "local":
                path = str(source.get("path", ""))
                if not path.startswith("./"):
                    problems.append(f"{tag}: локальный путь должен начинаться с «./»")
            if kind in ("url", "git-subdir") and not str(source.get("url", "")):
                problems.append(f"{tag}: у git-источника нет «url»")
        elif not source:
            problems.append(f"{tag}: нет поля «source»")
    return problems


def check_agents_skills_layer() -> list[str]:
    """Слой .agents/skills: индекс .agents/skills.json + материализатор agent_link.py.

    Слой — обычные файлы: индекс перечисляет все навыки репозитория,
    а tools/agent_link.py разворачивает .agents/skills из skills/ при
    необходимости (копиями или ссылками). Симлинки в репозитории не нужны.
    """
    problems: list[str] = []
    if not AGENTS_INDEX.exists():
        return [f"файл не найден: {AGENTS_INDEX.relative_to(ROOT)}"]
    if not AGENT_LINK.exists():
        problems.append(f"файл не найден: {AGENT_LINK.relative_to(ROOT)}")
    data, err = _load(AGENTS_INDEX)
    if err:
        return problems + [err]
    items = data.get("skills") or []
    indexed = {}
    for item in items:
        slug = str(item.get("slug", "")).strip()
        path = str(item.get("path", "")).strip()
        if not slug:
            problems.append(".agents/skills.json: запись без slug")
            continue
        if slug in indexed:
            problems.append(f".agents/skills.json: дубль навыка «{slug}»")
        indexed[slug] = path or f"skills/{slug}"
    slugs = {d.name for d in kit.skill_dirs(ROOT)}
    for slug in sorted(slugs - set(indexed)):
        problems.append(f".agents/skills.json: нет навыка «{slug}»")
    for slug in sorted(set(indexed) - slugs):
        problems.append(f".agents/skills.json: лишний навык «{slug}»")
    for slug, path in sorted(indexed.items()):
        if not (ROOT / path / "SKILL.md").exists():
            problems.append(f".agents/skills.json: «{slug}» → {path}: нет SKILL.md")
    # Если слой уже развёрнут, он должен совпадать с индексом.
    if AGENTS_SKILLS.is_dir():
        present = {p.name for p in AGENTS_SKILLS.iterdir() if not p.name.startswith(".")}
        for slug in sorted(present - set(indexed)):
            problems.append(f".agents/skills: лишний каталог «{slug}»")
        for slug in sorted(set(indexed) - present):
            problems.append(f".agents/skills: не развёрнут навык «{slug}» (python3 tools/agent_link.py)")
    return problems


def check_versions_aligned() -> list[str]:
    """Версии всех манифестов должны совпадать с версией репозитория."""
    version = repo_version()
    problems: list[str] = []
    if not version:
        return ["package.json: нет версии репозитория"]
    for path in (PORTABLE_PLUGIN, CODEX_PLUGIN, GEMINI_PLUGIN, SERVER_JSON):
        data, err = _load(path)
        if err or not data:
            continue
        found = str(data.get("version", ""))
        if found and found != version:
            problems.append(
                f"{path.relative_to(ROOT)}: версия «{found}» не совпадает с «{version}»"
            )
    for entry in (data for data, _ in [_load(CODEX_MARKETPLACE)] if data):
        for plugin in entry.get("plugins", []) or []:
            found = str(plugin.get("version", ""))
            if found and found != version:
                problems.append(
                    f".agents/plugins/marketplace.json: версия «{found}» не совпадает с «{version}»"
                )
    return problems


def check_no_banned_words() -> list[str]:
    """В публичных текстах манифестов и документации нет запрещённых слов."""
    problems: list[str] = []
    for path in PUBLIC_TEXTS:
        if not path.exists():
            continue
        text = path.read_text(encoding="utf-8")
        for word in _banned(text):
            problems.append(f"{path.relative_to(ROOT)}: запрещённое слово «{word}»")
    return problems


def check_pins_updated() -> list[str]:
    """В манифестах и документации нет старой закреплённой версии пакета."""
    problems: list[str] = []
    version = repo_version()
    for path in (PORTABLE_PLUGIN, CODEX_PLUGIN, GEMINI_PLUGIN, AGENTS_MD,
                 ROOT / "README.md", ROOT / "README.en.md",
                 ROOT / "docs" / "codex-gemini-install.md"):
        if not path.exists():
            continue
        text = path.read_text(encoding="utf-8")
        for hit in re.findall(r"@szhmi/st-skills@[\d.]+", text):
            if hit != f"@szhmi/st-skills@{version}":
                problems.append(f"{path.relative_to(ROOT)}: устаревшая версия пакета «{hit}»")
    return problems


def check_skill_count() -> list[str]:
    """Количество навыков должно совпадать с заявленным в манифестах."""
    problems: list[str] = []
    count = len(kit.skill_dirs(ROOT))
    if count < 80:
        problems.append(f"найдено навыков: {count} — ожидалось не меньше 80")
    data, _ = _load(PORTABLE_PLUGIN)
    description = str((data or {}).get("description", ""))
    if description and f"{count} " not in description:
        problems.append(f"plugin.json: в описании нет числа навыков «{count}»")
    return problems


CHECKS = (
    ("портативный манифест plugin.json", check_portable_manifest),
    ("манифест Codex .codex-plugin/plugin.json", check_codex_manifest),
    ("манифест Gemini gemini-extension.json", check_gemini_manifest),
    ("контекстный файл AGENTS.md", check_agents_md),
    ("маркетплейс Codex .agents/plugins/marketplace.json", check_codex_marketplace),
    ("слой навыков .agents/skills", check_agents_skills_layer),
    ("совпадение версий манифестов", check_versions_aligned),
    ("отсутствие запрещённых слов", check_no_banned_words),
    ("актуальные версии пакета в текстах", check_pins_updated),
    ("количество навыков", check_skill_count),
)


def run_checks() -> list[str]:
    problems: list[str] = []
    for _, fn in CHECKS:
        problems.extend(fn())
    return problems


def self_test() -> int:
    """Самопроверка инструмента (не меньше 10 проверок)."""
    version = repo_version()
    checks = [
        ("репозиторий читается", lambda: bool(repo_version())),
        ("версия semver", lambda: bool(VERSION_RE.match(version))),
        ("portable: схема", lambda: PORTABLE_SCHEMA in PORTABLE_PLUGIN.read_text(encoding="utf-8")),
        ("portable: имя", lambda: str(_load(PORTABLE_PLUGIN)[0].get("name")) == "st-skills"),
        ("portable: подсказки", lambda: len(_load(PORTABLE_PLUGIN)[0].get("suggestedPrompts", [])) >= 2),
        ("codex: путь навыков", lambda: _load(CODEX_PLUGIN)[0].get("skills") == "./skills/"),
        ("codex: русские и английские подсказки", lambda: check_codex_manifest() == []),
        ("gemini: контекстный файл существует", lambda: (ROOT / str(_load(GEMINI_PLUGIN)[0].get("contextFileName"))).exists()),
        ("marketplace: политика и категория", lambda: check_codex_marketplace() == []),
        ("слой .agents/skills полон (индекс + agent_link.py)", lambda: check_agents_skills_layer() == []),
        ("запрещённые слова не найдены", lambda: check_no_banned_words() == []),
        ("детектор запрещённых слов работает", lambda: _banned("текст писал ИИ") != []),
        ("детектор слова AI работает", lambda: _banned("plain AI text") != []),
        ("чистый текст проходит", lambda: _banned("обычный текст") == []),
        ("версии совпадают", lambda: check_versions_aligned() == []),
        ("число навыков консистентно", lambda: check_skill_count() == []),
        ("старых пинов нет", lambda: check_pins_updated() == []),
    ]
    return kit.run_self_test(checks)


def demo() -> int:
    """Показать состояние манифестов."""
    print(f"корень: {ROOT}")
    print(f"версия репозитория: {repo_version() or '—'}")
    for path in (PORTABLE_PLUGIN, CODEX_PLUGIN, GEMINI_PLUGIN, AGENTS_MD,
                 CODEX_MARKETPLACE, ROOT / ".claude-plugin" / "plugin.json"):
        state = "есть" if path.exists() else "нет"
        print(f"- {path.relative_to(ROOT)}: {state}")
    slugs = kit.skill_dirs(ROOT)
    index, _ = _load(AGENTS_INDEX)
    indexed = len((index or {}).get("skills") or [])
    layered = len([p for p in AGENTS_SKILLS.iterdir() if not p.name.startswith(".")]) if AGENTS_SKILLS.is_dir() else 0
    print(f"навыков: {len(slugs)}; в индексе .agents/skills.json: {indexed}; развёрнуто в .agents/skills: {layered}")
    problems = run_checks()
    print(f"ошибок: {len(problems)}")
    for p in problems:
        print(f"  - {p}")
    return 0


def main() -> int:
    parser = argparse.ArgumentParser(
        description="Проверка манифестов Codex, Gemini CLI и слоя .agents/skills.",
    )
    kit.add_common_args(parser, with_json=False)
    args = parser.parse_args()
    if args.self_test:
        return self_test()
    if args.demo:
        return demo()
    problems = run_checks()
    for p in problems:
        print(p)
    print(f"ошибок: {len(problems)}")
    return 1 if problems else 0


if __name__ == "__main__":
    sys.exit(main())
