#!/usr/bin/env python3
"""skill-manifest — сверка и генерация manifest.yaml навыков.

Режимы:
  --check          сверяет manifest.yaml с skill.yaml и taxonomy.json;
  --generate SLUG  пересобирает manifest.yaml по правилам platform/gen_manifests.py;
  --index          печатает таблицу «категория → навыки» и общее число навыков.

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
    REQUIRED_MANIFEST_FIELDS,
    add_common_args,
    frontmatter,
    load_taxonomy,
    read_text,
    run_self_test,
    skill_dirs,
    slug_to_category,
)

STATUS_DEFAULT = "beta"


def load_manifest(directory: Path) -> dict:
    path = directory / "manifest.yaml"
    if not path.exists():
        return {}
    try:
        data = mini_yaml.load_path(path) or {}
    except Exception:
        return {}
    return data if isinstance(data, dict) else {}


def load_skill_yaml(directory: Path) -> dict:
    path = directory / "skill.yaml"
    if not path.exists():
        return {}
    try:
        data = mini_yaml.load_path(path) or {}
    except Exception:
        return {}
    return data if isinstance(data, dict) else {}


def check_skill(directory: Path, tax_map: dict) -> list[dict]:
    """Сверить manifest.yaml с skill.yaml. Возвращает список расхождений."""
    problems: list[dict] = []
    slug = directory.name
    manifest = load_manifest(directory)
    skill_yaml = load_skill_yaml(directory)
    if not manifest:
        return [{"level": "ERROR", "message": "нет manifest.yaml или он не разобран"}]
    if not skill_yaml:
        return [{"level": "ERROR", "message": "нет skill.yaml или он не разобран"}]

    for field in REQUIRED_MANIFEST_FIELDS:
        if field not in manifest or manifest.get(field) in (None, "", []):
            problems.append({"level": "ERROR", "message": f"нет поля {field}"})

    if manifest.get("name") != skill_yaml.get("name"):
        problems.append({"level": "ERROR",
                         "message": f"name: manifest={manifest.get('name')} != skill.yaml={skill_yaml.get('name')}"})
    if manifest.get("slug") != slug:
        problems.append({"level": "ERROR", "message": f"slug: {manifest.get('slug')} != {slug}"})
    if str(manifest.get("version")) != str(skill_yaml.get("version")):
        problems.append({"level": "ERROR",
                         "message": f"version: manifest={manifest.get('version')} != skill.yaml={skill_yaml.get('version')}"})
    if str(manifest.get("description", "")).strip() != str(skill_yaml.get("description", "")).strip():
        problems.append({"level": "ERROR", "message": "description в manifest.yaml не совпадает с skill.yaml"})

    # категория против taxonomy.json
    tax_cat = tax_map.get(slug)
    if tax_cat and manifest.get("category") != tax_cat:
        problems.append({"level": "ERROR",
                         "message": f"category: manifest={manifest.get('category')} != taxonomy={tax_cat}"})

    # tools против modes
    modes = [str(m) for m in (skill_yaml.get("modes") or [])]
    tools = [str(t) for t in (manifest.get("tools") or [])]
    if sorted(modes) != sorted(tools):
        problems.append({"level": "ERROR", "message": f"tools {tools} != modes {modes}"})

    # inputs против input_schema
    schema = skill_yaml.get("input_schema") or {}
    props = list((schema.get("properties") or {}).keys()) if isinstance(schema, dict) else []
    inputs = [str(i) for i in (manifest.get("inputs") or [])]
    if props and sorted(props) != sorted(inputs):
        problems.append({"level": "ERROR", "message": f"inputs {inputs} != input_schema.properties {props}"})

    # permissions против read_only/network
    perms = [str(p) for p in (manifest.get("permissions") or [])]
    if skill_yaml.get("read_only") is True and "read_only" not in perms:
        problems.append({"level": "ERROR", "message": "skill.yaml read_only=true, но в permissions нет read_only"})
    if skill_yaml.get("network") is True and "network" not in perms:
        problems.append({"level": "ERROR", "message": "skill.yaml network=true, но в permissions нет network"})

    # примеры и evals существуют
    for rel in list(manifest.get("examples") or []) + list(manifest.get("evals") or []):
        if not (directory / str(rel)).exists():
            problems.append({"level": "ERROR", "message": f"нет файла {rel}"})

    # лицензия согласована с SKILL.md
    fm = frontmatter(read_text(directory / "SKILL.md"))
    fm_license = fm.get("license")
    if fm_license and manifest.get("license") and fm_license != manifest.get("license"):
        problems.append({"level": "ERROR",
                         "message": f"license: manifest={manifest.get('license')} != SKILL.md={fm_license}"})
    return problems


def check_all(root: Path | None = None) -> dict:
    root = root or Path(__file__).resolve().parents[1]
    tax_map = slug_to_category(load_taxonomy(root))
    results = []
    for d in skill_dirs(root):
        problems = check_skill(d, tax_map)
        results.append({
            "slug": d.name,
            "ok": not any(p["level"] == "ERROR" for p in problems),
            "problems": problems,
        })
    return {
        "root": str(root),
        "skills": len(results),
        "ok": sum(1 for r in results if r["ok"]),
        "errors": sum(1 for r in results if not r["ok"]),
        "results": results,
    }


def build_manifest(directory: Path, tax_map: dict) -> str:
    """Собрать manifest.yaml по правилам platform/gen_manifests.py."""
    slug = directory.name
    skill_yaml = load_skill_yaml(directory)
    old = load_manifest(directory)
    fm = frontmatter(read_text(directory / "SKILL.md"))

    name = skill_yaml.get("name") or slug
    version = str(skill_yaml.get("version") or "0.1.0")
    description = str(skill_yaml.get("description") or fm.get("description") or "")
    summary = str(skill_yaml.get("summary") or old.get("summary") or "")
    category = tax_map.get(slug) or old.get("category") or "misc"
    subgroup = old.get("subgroup") or ""

    schema = skill_yaml.get("input_schema") or {}
    props = list((schema.get("properties") or {}).keys()) if isinstance(schema, dict) else []
    inputs = props or [str(i) for i in (old.get("inputs") or [])] or ["input"]
    out_schema = skill_yaml.get("output_schema") or {}
    out_props = list((out_schema.get("properties") or {}).keys()) if isinstance(out_schema, dict) else []
    outputs = out_props or ["data"]
    tools = [str(m) for m in (skill_yaml.get("modes") or [])] or ["cli"]

    perms = ["read_only"]
    if skill_yaml.get("read_only") is not True:
        perms = [p for p in perms if p != "read_only"]
    perms.append("no_secrets")
    if skill_yaml.get("network") is True:
        perms.append("network")

    examples = [str(e) for e in (old.get("examples") or [])] or ["examples/demo.md"]
    evals = [str(e) for e in (old.get("evals") or [])] or ["evals/smoke.yaml"]
    license_name = fm.get("license") or old.get("license") or "MIT"
    tags = [str(t) for t in (old.get("tags") or [])] or [category, STATUS_DEFAULT]
    if category not in tags:
        tags.insert(0, category)

    def q(value: str) -> str:
        text = " ".join(str(value).split()).replace('"', "'")
        if re.fullmatch(r"[A-Za-z0-9_.\-]+", text):
            return text
        return '"' + text + '"'

    lines = [
        f"name: {name}",
        f"slug: {slug}",
        f"version: {version}",
        f"category: {category}",
    ]
    if subgroup:
        lines.append(f"subgroup: {subgroup}")
    lines += [
        f"description: {q(description)}",
        f"summary: {q(summary)}",
        "inputs:",
    ]
    lines += [f"  - {q(i)}" for i in inputs]
    lines.append("outputs:")
    lines += [f"  - {q(o)}" for o in outputs]
    lines.append("tools: [" + ", ".join(tools) + "]")
    lines.append("permissions: [" + ", ".join(perms) + "]")
    lines.append("examples:")
    lines += [f"  - {e}" for e in examples]
    lines.append("evals:")
    lines += [f"  - {e}" for e in evals]
    lines.append(f"license: {license_name}")
    lines.append("tags: [" + ", ".join(tags) + "]")
    return "\n".join(lines) + "\n"


def generate(slug: str, root: Path | None = None, write: bool = True) -> dict:
    root = root or Path(__file__).resolve().parents[1]
    tax_map = slug_to_category(load_taxonomy(root))
    dirs = {d.name: d for d in skill_dirs(root)}
    if slug not in dirs:
        return {"ok": False, "error": f"навык {slug} не найден"}
    directory = dirs[slug]
    content = build_manifest(directory, tax_map)
    target = directory / "manifest.yaml"
    changed = not target.exists() or target.read_text(encoding="utf-8") != content
    if write and changed:
        target.write_text(content, encoding="utf-8")
    return {"ok": True, "slug": slug, "changed": changed, "written": bool(write and changed),
            "path": str(target), "content": content}


def build_index(root: Path | None = None) -> dict:
    """Таблица «категория → навыки»."""
    root = root or Path(__file__).resolve().parents[1]
    tax_map = slug_to_category(load_taxonomy(root))
    categories: dict[str, list[str]] = {}
    for d in skill_dirs(root):
        manifest = load_manifest(d)
        cat = manifest.get("category") or tax_map.get(d.name) or "misc"
        categories.setdefault(str(cat), []).append(d.name)
    return {"total": sum(len(v) for v in categories.values()),
            "categories": {k: sorted(v) for k, v in sorted(categories.items())}}


def print_index(index: dict) -> None:
    print(f"skill-manifest: навыков всего — {index['total']}, категорий — {len(index['categories'])}")
    for cat, slugs in index["categories"].items():
        print(f"  {cat} ({len(slugs)}): {', '.join(slugs)}")


def print_check(report: dict) -> None:
    print(f"skill-manifest --check: проверено {report['skills']} навыков")
    for r in report["results"]:
        if r["ok"]:
            print(f"  {r['slug']}: OK")
        else:
            print(f"  {r['slug']}: расхождения")
            for p in r["problems"]:
                print(f"    [{p['level']}] {p['message']}")
    print(f"Итог: без расхождений — {report['ok']}, с расхождениями — {report['errors']}")


def demo() -> int:
    print("=== demo: skill-manifest ===")
    report = check_all()
    print(f"навыков: {report['skills']}, без расхождений: {report['ok']}")
    for r in report["results"]:
        if not r["ok"]:
            print(f"  {r['slug']}: {r['problems'][0]['message']}")
    index = build_index()
    print("категории:")
    for cat, slugs in index["categories"].items():
        print(f"  {cat}: {len(slugs)} навыков")
    gen = generate("a11y-audit", write=False)
    print(f"генерация manifest для a11y-audit: изменений {gen['changed']}")
    return 0


def _demo_skill_dir(base: Path) -> Path:
    """Создать синтетический навык для самопроверки (без зависимости от репозитория)."""
    d = base / "skills" / "demo-skill"
    (d / "examples").mkdir(parents=True, exist_ok=True)
    (d / "evals").mkdir(parents=True, exist_ok=True)
    (d / "skill.yaml").write_text(
        'name: demo-skill\nversion: 0.1.0\ndescription: "Тестовый навык"\n'
        'modes: [cli, npm]\nread_only: true\nnetwork: false\n'
        'input_schema:\n  type: object\n  properties:\n    input:\n      type: string\n'
        'output_schema:\n  type: object\n  properties:\n    data:\n      type: string\n',
        encoding="utf-8")
    (d / "SKILL.md").write_text(
        '---\nname: demo-skill\ndescription: "Тестовый навык"\nlicense: MIT\n---\n\n# demo-skill\n',
        encoding="utf-8")
    (d / "examples" / "demo.md").write_text("# Демо\n", encoding="utf-8")
    (d / "evals" / "smoke.yaml").write_text("exit_code: 0\n", encoding="utf-8")
    (base / "taxonomy.json").write_text(
        json.dumps({"categories": {"marketing": ["demo-skill"]}}, ensure_ascii=False), encoding="utf-8")
    return d


def self_test() -> int:
    import tempfile
    report = check_all()
    index = build_index()
    gen = generate("a11y-audit", write=False)
    manifest = load_manifest(Path(__file__).resolve().parents[1] / "skills" / "a11y-audit")
    with tempfile.TemporaryDirectory() as tmp:
        base = Path(tmp)
        d = _demo_skill_dir(base)
        tax = {"demo-skill": "marketing"}
        gen_demo = generate("demo-skill", root=base, write=True)
        good = check_skill(d, tax)
        # искусственное расхождение: категория не та
        bad = check_skill(d, {"demo-skill": "sales"})
    checks = [
        ("навыки найдены", lambda: report["skills"] > 0),
        ("проверка выполнена по всем навыкам", lambda: report["skills"] == len(skill_dirs())),
        ("синтетический навык без расхождений", lambda: not any(p["level"] == "ERROR" for p in good)),
        ("расхождение категории найдено", lambda: any(p["level"] == "ERROR" for p in bad)),
        ("индекс содержит все навыки", lambda: index["total"] == report["skills"]),
        ("в индексе 9 категорий", lambda: len(index["categories"]) == 9),
        ("категории отсортированы", lambda: list(index["categories"]) == sorted(index["categories"])),
        ("генерация синтетического навыка отмечает изменение",
         lambda: gen_demo["changed"] is True),
        ("сгенерированный manifest содержит slug", lambda: "slug: demo-skill" in gen_demo["content"]),
        ("сгенерированный manifest содержит license", lambda: "license: MIT" in gen_demo["content"]),
        ("сгенерированный manifest содержит evals", lambda: "evals/smoke.yaml" in gen_demo["content"]),
        ("в манифесте на диске есть поля", lambda: all(f in manifest for f in REQUIRED_MANIFEST_FIELDS)),
        ("неизвестный слаг даёт ошибку", lambda: generate("__нет__", write=False)["ok"] is False),
        ("генерация ничего не пишет при write=False",
         lambda: generate("a11y-audit", write=False)["written"] is False),
        ("генерация a11y-audit выполнена", lambda: gen["ok"] is True),
    ]
    return run_self_test(checks)


def main() -> int:
    parser = argparse.ArgumentParser(description="skill-manifest — сверка и генерация manifest.yaml")
    parser.add_argument("--check", action="store_true", help="сверить manifest.yaml с skill.yaml")
    parser.add_argument("--generate", metavar="SLUG", help="пересобрать manifest.yaml навыка")
    parser.add_argument("--index", action="store_true", help="таблица «категория → навыки»")
    parser.add_argument("--root", help="корень репозитория")
    add_common_args(parser)
    args = parser.parse_args()

    if args.demo:
        return demo()
    if args.self_test:
        return self_test()

    root = Path(args.root) if args.root else None
    did = False
    if args.generate:
        did = True
        gen = generate(args.generate, root=root, write=True)
        if args.json:
            print(json.dumps({k: v for k, v in gen.items() if k != "content"}, ensure_ascii=False, indent=2))
        else:
            if not gen["ok"]:
                print("Ошибка:", gen["error"])
                return 1
            print(f"manifest.yaml для {gen['slug']}: {'обновлён' if gen['changed'] else 'без изменений'} ({gen['path']})")
    if args.check or not did:
        report = check_all(root)
        if args.json:
            print(json.dumps(report, ensure_ascii=False, indent=2))
        else:
            print_check(report)
        return 1 if report["errors"] else 0
    if args.index:
        index = build_index(root)
        if args.json:
            print(json.dumps(index, ensure_ascii=False, indent=2))
        else:
            print_index(index)
    return 0


if __name__ == "__main__":
    sys.exit(main())
