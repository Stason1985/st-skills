---
name: browser-qa-check
description: "Verifies a user flow against local HTML snapshots: text, selector, missing element, form fields. Keywords: browser, flow, test, snapshot, smoke, проверка."
license: MIT
---

# Browser Check — web flow verification from snapshots

## What it does

Describes a flow in a JSON file and checks it against local HTML snapshots — no network, no
browser. Each step carries a page, expected text, a selector, an absent element, form field
values or a page title.

Return codes: `0` — every step passed, `1` — a step failed, `2` — bad input.

## Запуск

```bash
python3 skills/browser-qa-check/scripts/browser_check.py flow.json
python3 skills/browser-qa-check/scripts/browser_check.py flow.json --json
python3 skills/browser-qa-check/scripts/browser_check.py --demo
```

## Демо

Прогоняет оффлайн-сценарий из трёх шагов: главная, поля формы, страница благодарности.

## Notes

The code and the texts of this skill are original and written from scratch; the licence is MIT. The skill works fully offline: standard library only, no API keys, no network calls.
