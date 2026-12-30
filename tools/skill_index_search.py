#!/usr/bin/env python3
"""skill-index-search — поиск навыка по задаче на русском или английском.

Источник данных — catalog.json (и packs.json с публичными тарифами).
Ищет по name, slug, task, description, triggers и capabilities, печатает top-N
с категорией, ценой (по тарифам packs.json) и eval-баллом.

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
    ROOT,
    add_common_args,
    load_catalog,
    normalize_text,
    run_self_test,
    stem,
    tokens,
)

PACKS_PATH = ROOT / "packs.json"


def price_for(skill: dict, packs: dict) -> str:
    """Человекочитаемая цена по публичным тарифам packs.json."""
    slug = skill.get("slug")
    tiers = ((packs.get("pricing") or {}).get("tiers")) or []
    names = []
    for tier in tiers:
        includes = tier.get("includes") or []
        if slug in includes:
            price = tier.get("priceRub")
            period = tier.get("period") or ""
            names.append(f"{tier.get('title')} — {price} ₽ {period}".strip())
    if skill.get("free"):
        return "Free (0 ₽)" + (f"; {', '.join(names)}" if names else "")
    if names:
        return "; ".join(names)
    return "не продаётся отдельно (в составе Pro/Lifetime)"


def skill_blob(skill: dict) -> dict[str, str]:
    """Нормализованные поля навыка для поиска."""
    return {
        "name": normalize_text(str(skill.get("name") or "")),
        "slug": normalize_text(str(skill.get("slug") or "")),
        "task": normalize_text(str(skill.get("task") or "")),
        "description": normalize_text(str(skill.get("description") or "")),
        "triggers": normalize_text(" ".join(skill.get("triggers") or [])),
        "capabilities": normalize_text(" ".join(skill.get("capabilities") or [])),
    }


def word_stems(text: str) -> set[str]:
    """Набор основ слов текста — по ним идёт сравнение (без ложных подстрок)."""
    words = tokens(text)
    out = set()
    for w in words:
        out.add(w)
        out.add(stem(w))
    return out


WEIGHTS = {"name": 6, "slug": 6, "task": 3, "triggers": 3, "description": 2, "capabilities": 1}


def score_skill(skill: dict, query: str) -> tuple[float, list[str]]:
    """Оценка совпадения навыка с запросом и список совпавших слов."""
    blob = skill_blob(skill)
    score = 0.0
    hits: list[str] = []
    q_norm = normalize_text(query)
    for word in tokens(query):
        w_stem = stem(word)
        for field, weight in WEIGHTS.items():
            text = blob.get(field, "")
            if not text:
                continue
            if w_stem and w_stem in word_stems(text):
                score += weight
                hits.append(word)
                break
    # бонус за точную фразу в названии/заголовке/описании
    if q_norm and len(q_norm) > 3:
        for field in ("task", "name", "slug", "description"):
            if q_norm in blob.get(field, ""):
                score += 8
                break
    return score, sorted(set(hits))


def search(query: str, top: int = 5, catalog: dict | None = None) -> list[dict]:
    """Поиск по каталогу навыков."""
    catalog = catalog if catalog is not None else load_catalog()
    packs = {}
    if PACKS_PATH.exists():
        try:
            packs = json.loads(PACKS_PATH.read_text(encoding="utf-8"))
        except Exception:
            packs = {}
    results = []
    for skill in catalog.get("skills") or []:
        score, hits = score_skill(skill, query)
        if score <= 0:
            continue
        results.append({
            "slug": skill.get("slug"),
            "task": skill.get("task"),
            "category": skill.get("category"),
            "access": skill.get("access"),
            "free": bool(skill.get("free")),
            "price": price_for(skill, packs),
            "eval_score": skill.get("eval_score"),
            "score": round(score, 1),
            "matches": hits,
        })
    results.sort(key=lambda r: (-r["score"], r["slug"]))
    return results[:top]


def print_results(query: str, results: list[dict]) -> None:
    if not results:
        print(f"По запросу «{query}» ничего не найдено")
        return
    print(f"Запрос: «{query}» — найдено {len(results)}")
    for i, r in enumerate(results, 1):
        print(f"  {i}. {r['slug']} — {r['task']}")
        print(f"     категория: {r['category']} | доступ: {r['access']} | цена: {r['price']} | eval: {r['eval_score']}")
        print(f"     совпадения: {', '.join(r['matches']) or '—'} | вес: {r['score']}")


def demo() -> int:
    print("=== demo: skill-index-search ===")
    for query in ("нужно написать холодное письмо", "аудит доступности"):
        results = search(query, top=3)
        print(f"\nЗапрос: «{query}»")
        for r in results:
            print(f"  {r['slug']} — {r['task']} (категория {r['category']}, eval {r['eval_score']})")
    return 0


def self_test() -> int:
    catalog = load_catalog()
    cold = search("нужно написать холодное письмо", top=5, catalog=catalog)
    a11y = search("аудит доступности", top=5, catalog=catalog)
    checks = [
        ("каталог загружен", lambda: len(catalog.get("skills") or []) > 0),
        ("поиск находит навыки", lambda: len(cold) > 0),
        ("«холодное письмо» → cold-email-writer", lambda: cold and cold[0]["slug"] == "cold-email-writer"),
        ("«аудит доступности» → a11y-audit", lambda: a11y and a11y[0]["slug"] == "a11y-audit"),
        ("у результата есть категория", lambda: all(r["category"] for r in cold)),
        ("у результата есть eval-балл", lambda: all(isinstance(r["eval_score"], int) for r in cold)),
        ("у результата есть цена", lambda: all(r["price"] for r in cold)),
        ("top-N соблюдается", lambda: len(search("аудит", top=2, catalog=catalog)) <= 2),
        ("бессмысленный запрос даёт пусто", lambda: search("квантовая хромодинамика", top=5, catalog=catalog) == []),
        ("английский запрос работает",
         lambda: (search("cold email outreach", top=3, catalog=catalog) or [{}])[0].get("slug") == "cold-email-writer"),
        ("поиск по ключу тоже работает", lambda: search("pdf", top=3, catalog=catalog) != []),
        ("результаты отсортированы по весу",
         lambda: all(cold[i]["score"] >= cold[i + 1]["score"] for i in range(len(cold) - 1))),
        ("совпадения непустые", lambda: all(r["matches"] for r in cold)),
        ("цены берутся из packs.json", lambda: "₽" in price_for({"slug": "a11y-audit", "free": False}, json.loads(PACKS_PATH.read_text(encoding="utf-8")))),
    ]
    return run_self_test(checks)


def main() -> int:
    parser = argparse.ArgumentParser(description="skill-index-search — поиск навыка по задаче")
    parser.add_argument("query", nargs="?", help="запрос на русском или английском")
    parser.add_argument("--top", type=int, default=5, help="сколько результатов показать (по умолчанию 5)")
    add_common_args(parser)
    args = parser.parse_args()

    if args.demo:
        return demo()
    if args.self_test:
        return self_test()
    if not args.query:
        parser.error("нужен запрос: например «нужно написать холодное письмо»")

    results = search(args.query, top=args.top)
    if args.json:
        print(json.dumps({"query": args.query, "results": results}, ensure_ascii=False, indent=2))
    else:
        print_results(args.query, results)
    return 0 if results else 1


if __name__ == "__main__":
    try:
        sys.exit(main())
    except BrokenPipeError:
        sys.exit(0)
