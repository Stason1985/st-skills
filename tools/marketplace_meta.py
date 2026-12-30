#!/usr/bin/env python3
"""skill-marketplace-seo — метаданные навыков для витрин (npm, GitHub, маркетплейс).

Для каждого навыка собирает:
  * title (до 60 символов), description (до 160 символов);
  * 5–10 ключевых слов;
  * категорию и теги;
  * npm-теги и GitHub-топики.

Результат: marketplace/metadata.json и marketplace/<slug>.md.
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
from _stkit import (  # noqa: E402
    MARKETPLACE_DIR,
    ROOT,
    add_common_args,
    load_catalog,
    read_text,
    run_self_test,
    skill_dirs,
)

TITLE_MAX = 60
DESCRIPTION_MAX = 160
KEYWORDS_MIN = 5
KEYWORDS_MAX = 10
COMMON_TAGS = ("st-skills", "ai-skills", "offline", "deterministic", "python", "cli")


def cut(text: str, limit: int) -> str:
    """Обрезать по границе слова и поставить многоточие."""
    text = " ".join(str(text).split())
    if len(text) <= limit:
        return text
    cut_text = text[:limit - 1].rsplit(" ", 1)[0]
    return cut_text.rstrip(" ,;:-") + "…"


def keywords_for(skill: dict, tags: list[str]) -> list[str]:
    """5–10 ключевых слов: триггеры, теги, слова из названия."""
    out: list[str] = []
    seen = set()

    def add(value: str) -> None:
        value = " ".join(str(value).split()).strip(" .,:;")
        if not value:
            return
        key = value.lower()
        if key in seen or len(value) > 40:
            return
        seen.add(key)
        out.append(value)

    for trigger in (skill.get("triggers") or [])[:4]:
        add(trigger)
    for tag in tags:
        add(tag)
    for word in re.split(r"[\s\-_/]+", str(skill.get("slug") or "")):
        if len(word) > 2:
            add(word)
    for word in re.split(r"[\s\-_/(),.]+", str(skill.get("task") or "")):
        if len(word) > 3 and word.lower() not in ("для", "и", "на", "по"):
            add(word)
    return out[:KEYWORDS_MAX]


def npm_tags(skill: dict, tags: list[str]) -> list[str]:
    """Теги для npm-пакета."""
    out = ["st-skills", str(skill.get("category") or "misc"), "offline", "deterministic", "cli"]
    out.extend(t for t in tags if t and t not in out)
    out.extend(["ai-skills", "no-api-keys", "python312"])
    seen = set()
    clean = []
    for tag in out:
        key = tag.lower().replace(" ", "-")
        if key in seen:
            continue
        seen.add(key)
        clean.append(key)
    return clean[:15]


def github_topics(skill: dict, tags: list[str]) -> list[str]:
    """Топики для GitHub."""
    out = ["st-skills", "ai-skills", "agent-skills", "offline", "deterministic"]
    out.append(str(skill.get("category") or "misc"))
    out.append(str(skill.get("slug") or ""))
    out.extend(t.lower().replace(" ", "-") for t in tags)
    seen = set()
    clean = []
    for topic in out:
        topic = re.sub(r"[^a-z0-9\-]+", "-", topic.lower()).strip("-")
        if not topic or topic in seen:
            continue
        seen.add(topic)
        clean.append(topic)
    return clean[:15]


def build_metadata(slug: str, skill: dict, tags: list[str]) -> dict:
    """Метаданные одного навыка."""
    title = cut(skill.get("task") or slug, TITLE_MAX)
    description = cut(skill.get("description") or "", DESCRIPTION_MAX)
    return {
        "slug": slug,
        "title": title,
        "description": description,
        "keywords": keywords_for(skill, tags),
        "category": skill.get("category"),
        "version": skill.get("version"),
        "access": skill.get("access"),
        "free": bool(skill.get("free")),
        "npm_tags": npm_tags(skill, tags),
        "github_topics": github_topics(skill, tags),
        "tags": tags,
    }


def collect(root: Path | None = None) -> dict:
    """Собрать метаданные по всем навыкам каталога."""
    root = root or ROOT
    catalog = load_catalog(root / "catalog.json")
    skills = {s.get("slug"): s for s in catalog.get("skills") or []}
    items = []
    for directory in skill_dirs(root):
        slug = directory.name
        skill = skills.get(slug, {"slug": slug, "description": "", "task": slug})
        tags = []
        manifest = read_text(directory / "manifest.yaml")
        m = re.search(r"^tags:\s*\[(.*)\]", manifest, re.M)
        if m:
            tags = [t.strip() for t in m.group(1).split(",") if t.strip()]
        items.append(build_metadata(slug, skill, tags))
    return {"count": len(items), "skills": items}


def card_markdown(item: dict) -> str:
    """Карточка навыка для маркетплейса."""
    lines = [
        f"# {item['title']}",
        "",
        item["description"],
        "",
        f"- слаг: `{item['slug']}`",
        f"- категория: {item['category']}",
        f"- версия: {item['version']}",
        f"- доступ: {item['access']}" + (" (бесплатно)" if item["free"] else ""),
        "",
        "## Ключевые слова",
        "",
        ", ".join(item["keywords"]),
        "",
        "## npm-теги",
        "",
        ", ".join(item["npm_tags"]),
        "",
        "## GitHub-топики",
        "",
        ", ".join(item["github_topics"]),
        "",
    ]
    return "\n".join(lines)


def write_outputs(data: dict, out_dir: Path, only: str | None = None) -> dict:
    """Записать marketplace/metadata.json и карточки навыков."""
    out_dir.mkdir(parents=True, exist_ok=True)
    items = data["skills"] if only is None else [i for i in data["skills"] if i["slug"] == only]
    metadata = {"count": len(items), "skills": items}
    (out_dir / "metadata.json").write_text(
        json.dumps(metadata, ensure_ascii=False, indent=2), encoding="utf-8")
    written = []
    for item in items:
        path = out_dir / f"{item['slug']}.md"
        path.write_text(card_markdown(item), encoding="utf-8")
        written.append(str(path))
    return {"metadata": str(out_dir / "metadata.json"), "cards": written, "count": len(items)}


def demo() -> int:
    print("=== demo: skill-marketplace-seo ===")
    data = collect()
    print(f"навыков: {data['count']}")
    for item in data["skills"][:2]:
        print(f"  {item['slug']}: title ({len(item['title'])} симв.) — {item['title']}")
        print(f"    description ({len(item['description'])} симв.): {item['description'][:80]}…")
        print(f"    keywords ({len(item['keywords'])}): {', '.join(item['keywords'][:6])}")
        print(f"    npm tags: {', '.join(item['npm_tags'][:6])}")
        print(f"    github topics: {', '.join(item['github_topics'][:6])}")
    return 0


def self_test() -> int:
    data = collect()
    items = data["skills"]
    sample = items[0] if items else {}
    checks = [
        ("метаданные собраны", lambda: data["count"] > 0),
        ("title не длиннее 60", lambda: all(len(i["title"]) <= TITLE_MAX for i in items)),
        ("description не длиннее 160", lambda: all(len(i["description"]) <= DESCRIPTION_MAX for i in items)),
        ("keywords от 5 до 10", lambda: all(KEYWORDS_MIN <= len(i["keywords"]) <= KEYWORDS_MAX for i in items)),
        ("keywords уникальны внутри навыка", lambda: all(len(set(k.lower() for k in i["keywords"])) == len(i["keywords"]) for i in items)),
        ("у каждого навыка есть категория", lambda: all(i["category"] for i in items)),
        ("npm-теги не пустые", lambda: all(i["npm_tags"] for i in items)),
        ("github-топики не пустые", lambda: all(i["github_topics"] for i in items)),
        ("tопики в нижнем регистре", lambda: all(t == t.lower() for i in items for t in i["github_topics"])),
        ("есть slug", lambda: all(i["slug"] for i in items)),
        ("карточка markdown собирается", lambda: "# " in card_markdown(sample)),
        ("обрезка по границе слова", lambda: cut("одно два три четыре пять шесть", 20).endswith("…")),
        ("короткий текст не обрезается", lambda: cut("коротко", 60) == "коротко"),
        ("всего навыков совпадает с каталогом",
         lambda: data["count"] == len(skill_dirs(ROOT))),
    ]
    return run_self_test(checks)


def main() -> int:
    parser = argparse.ArgumentParser(description="skill-marketplace-seo — метаданные навыков для витрин")
    parser.add_argument("--slug", help="только один навык")
    parser.add_argument("--all", action="store_true", help="все навыки (по умолчанию)")
    parser.add_argument("--out", help="каталог для записи (по умолчанию marketplace/)")
    parser.add_argument("--dry-run", action="store_true", help="только показать, ничего не писать")
    add_common_args(parser)
    args = parser.parse_args()

    if args.demo:
        return demo()
    if args.self_test:
        return self_test()

    data = collect()
    if args.dry_run:
        for item in data["skills"]:
            if args.slug and item["slug"] != args.slug:
                continue
            print(f"{item['slug']}: {item['title']} | {len(item['keywords'])} keywords | {item['category']}")
        return 0
    out_dir = Path(args.out) if args.out else MARKETPLACE_DIR
    result = write_outputs(data, out_dir, args.slug)
    print(f"skill-marketplace-seo: записано карточек — {result['count']}, индекс — {result['metadata']}")
    return 0


if __name__ == "__main__":
    try:
        sys.exit(main())
    except BrokenPipeError:
        sys.exit(0)
