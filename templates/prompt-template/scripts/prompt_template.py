#!/usr/bin/env python3
"""prompt-template — сборка и проверка шаблонов промптов.

Использование:
    python3 prompt_template.py --file template.json --vars '{"name":"Анна"}'
    python3 prompt_template.py --file template.json --list-vars
    python3 prompt_template.py --file template.json --render out.md --vars vars.json
    python3 prompt_template.py --demo

Что делает:
  1) Читает шаблон (JSON): name, role, task, context, format, steps, examples,
     constraints, vars — список переменных вида {имя}.
  2) Проверяет шаблон: есть ли роль, задача, формат ответа, есть ли незакрытые
     переменные, одинаковые ли имена переменных, не пустые ли блоки.
  3) Подставляет значения переменных (--vars JSON-файл или строка).
  4) Печатает собранный промпт или список переменных.
  Код выхода: 0 — успех, 2 — есть проблемы в шаблоне, 1 — ошибка ввода.
"""
from __future__ import annotations

import argparse
import json
import re
import sys
from pathlib import Path

VAR_RE = re.compile(r"\{([a-zA-Z_а-яА-Я][\wа-яА-Я_]*)\}")


def load_json(path: str, what: str = "файл"):
    p = Path(path).expanduser()
    if not p.is_file():
        raise FileNotFoundError(f"{what.capitalize()} не найден: {p}")
    try:
        return json.loads(p.read_text(encoding="utf-8"))
    except json.JSONDecodeError as exc:
        raise ValueError(f"{what.capitalize()} не является JSON: {exc}") from exc


def blocks(template: dict) -> list[tuple[str, str]]:
    out: list[tuple[str, str]] = []
    for key in ("role", "task", "context", "format", "steps", "examples", "constraints"):
        val = template.get(key)
        if val in (None, "", [], {}):
            continue
        if isinstance(val, (list, tuple)):
            text = "\n".join(f"- {str(v)}" for v in val)
        else:
            text = str(val)
        out.append((key, text))
    return out


def find_vars(text: str) -> list[str]:
    seen: list[str] = []
    for m in VAR_RE.finditer(text):
        if m.group(1) not in seen:
            seen.append(m.group(1))
    return seen


def all_vars(template: dict) -> list[str]:
    out: list[str] = []
    for _, text in blocks(template):
        for v in find_vars(text):
            if v not in out:
                out.append(v)
    for v in template.get("vars") or []:
        if isinstance(v, dict):
            name = v.get("name")
        else:
            name = str(v)
        if name and name not in out:
            out.append(name)
    return out


def check(template: dict) -> dict:
    issues: list[str] = []
    warns: list[str] = []
    if not str(template.get("role", "")).strip():
        issues.append("не задана роль (role)")
    if not str(template.get("task", "")).strip():
        issues.append("не задана задача (task)")
    if not template.get("format"):
        issues.append("не задан формат ответа (format)")
    text = "\n".join(t for _, t in blocks(template))
    declared = [v.get("name") if isinstance(v, dict) else str(v)
                for v in (template.get("vars") or [])]
    used = find_vars(text)
    for d in declared:
        if d and d not in used:
            warns.append(f"переменная {d} объявлена, но не используется в тексте")
    for u in used:
        if u not in declared:
            warns.append(f"переменная {u} используется, но не объявлена в vars")
    if len(set(declared)) != len([d for d in declared if d]):
        issues.append("в vars есть повторяющиеся имена")
    if len(text) < 200:
        warns.append("текст шаблона короткий (меньше 200 символов)")
    return {"issues": issues, "warnings": warns, "ok": not issues}


def render(template: dict, values: dict) -> str:
    out: list[str] = []
    titles = {"role": "Роль", "task": "Задача", "context": "Контекст", "format": "Формат ответа",
              "steps": "Шаги", "examples": "Примеры", "constraints": "Ограничения"}
    for key, text in blocks(template):
        out.append(f"## {titles.get(key, key)}")
        out.append(text)
        out.append("")
    body = "\n".join(out)
    for name, value in values.items():
        body = body.replace("{" + name + "}", str(value))
    return body


def unresolved(text: str, values: dict) -> list[str]:
    return [v for v in find_vars(text) if v not in values]


DEMO_TEMPLATE = {
    "name": "Лид-квалификация недвижимости",
    "role": "Ты — менеджер по продаже новостроек.",
    "task": "Определи, насколько лид готов к покупке, и предложи следующий шаг.",
    "context": "Лид: {name}. Интересует объект: {object}. Бюджет: {budget}.",
    "format": "Ответ в 3 пунктах: интерес, риски, следующий шаг.",
    "steps": ["Уточни площадь и этаж", "Сравни с бюджетом", "Назначь звонок"],
    "constraints": ["Не называй цены, которых нет в данных", "Пиши кратко"],
    "vars": [
        {"name": "name", "description": "имя лида"},
        {"name": "object", "description": "объект"},
        {"name": "budget", "description": "бюджет"},
    ],
}


def _self_test() -> int:
    checks: list[tuple[str, bool]] = []

    def ck(name, cond):
        checks.append((name, bool(cond)))

    t = DEMO_TEMPLATE
    ck("блоки собраны", len(blocks(t)) >= 5)
    ck("переменные найдены", set(all_vars(t)) == {"name", "object", "budget"})
    ck("переменная из текста", "name" in find_vars(t["context"]))
    ck("шаги склеены", dict(blocks(t))["steps"].startswith("- "))

    chk = check(t)
    ck("шаблон валиден", chk["ok"] is True)
    ck("нет ошибок", chk["issues"] == [])
    ck("предупреждений нет", chk["warnings"] == [])

    bad = check({"role": "", "task": "", "format": ""})
    ck("пустой шаблон невалиден", bad["ok"] is False)
    ck("три ошибки", len(bad["issues"]) == 3)

    dup = check({**t, "vars": [{"name": "name"}, {"name": "name"}]})
    ck("повтор имён пойман", any("повторяющиеся" in i for i in dup["issues"]))

    unused = check({**t, "vars": t["vars"] + [{"name": "unused"}]})
    ck("неиспользуемая переменная", any("unused" in w for w in unused["warnings"]))
    undeclared = check({**t, "vars": [{"name": "name"}]})
    ck("необъявленная переменная", any("object" in w for w in undeclared["warnings"]))

    out = render(t, {"name": "Анна", "object": "ЖК Крокус 46,9 м2", "budget": "9 млн"})
    ck("подстановка работает", "Анна" in out and "{name}" not in out)
    ck("заголовки есть", "## Задача" in out)
    ck("незакрытых нет", unresolved(out, {"name": "Анна", "object": "x", "budget": "y"}) == [])
    ck("незакрытая найдена", unresolved("{name}", {}) == ["name"])

    ck("json сериализуется", isinstance(json.dumps(t, ensure_ascii=False), str))
    ck("список переменных не пуст", len(all_vars(t)) == 3)

    ok = all(c[1] for c in checks)
    for name, r in checks:
        if not r:
            print(f"FAIL: {name}")
    print(f"PASS {sum(1 for c in checks if c[1])}/{len(checks)}")
    return 0 if ok else 1


def main(argv=None) -> int:
    ap = argparse.ArgumentParser(description="prompt-template — сборка и проверка шаблонов промптов")
    ap.add_argument("--file", help="JSON с шаблоном")
    ap.add_argument("--vars", help="значения переменных: JSON-строка или путь к JSON")
    ap.add_argument("--render", help="файл для собранного промпта")
    ap.add_argument("--list-vars", action="store_true", help="показать переменные")
    ap.add_argument("--demo", action="store_true", help="демонстрационный прогон")
    args = ap.parse_args(argv)

    if args.demo:
        template = DEMO_TEMPLATE
        values = {"name": "Анна", "object": "ЖК Крокус 46,9 м2", "budget": "9 млн"}
    else:
        if not args.file:
            ap.print_help()
            return 1
        try:
            template = load_json(args.file, "шаблон")
            values = {}
            if args.vars:
                raw = args.vars.strip()
                if raw.startswith("{"):
                    values = json.loads(raw)
                else:
                    values = load_json(args.vars, "файл переменных")
        except (FileNotFoundError, ValueError, json.JSONDecodeError) as exc:
            print(str(exc), file=sys.stderr)
            return 1
        if not isinstance(template, dict):
            print("Ожидался JSON-объект с шаблоном", file=sys.stderr)
            return 1

    chk = check(template)
    if args.list_vars:
        for v in all_vars(template):
            print(v)
        return 0

    text = render(template, values)
    print(text)
    left = unresolved(text, values)
    if left:
        print("\nНезаполненные переменные: " + ", ".join(left), file=sys.stderr)
    if chk["issues"]:
        print("\nПроблемы шаблона:", file=sys.stderr)
        for i in chk["issues"]:
            print(f"  - {i}", file=sys.stderr)
    if chk["warnings"]:
        print("\nПредупреждения:", file=sys.stderr)
        for w in chk["warnings"]:
            print(f"  - {w}", file=sys.stderr)

    if args.render:
        op = Path(args.render).expanduser()
        op.parent.mkdir(parents=True, exist_ok=True)
        op.write_text(text, encoding="utf-8")
        print(f"\nПромпт записан: {op}")

    if args.demo:
        return 0
    return 0 if chk["ok"] else 2


if __name__ == "__main__":
    if len(sys.argv) > 1 and sys.argv[1] == "--self-test":
        sys.exit(_self_test())
    sys.exit(main())
