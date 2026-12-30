---
name: lead-form-check
description: "Проверка формы заявки: обязательные поля, подписи, отправка"
---

# Lead Form Check

Проверка формы заявки: обязательные поля, подписи, отправка Offline skill: Python 3.12 standard library only, no external APIs and no secrets.

## When it triggers

1. The user asks to solve the task with this skill.
2. There is input text or a file to process offline.
3. A deterministic check is needed without external services.

## Usage

```bash
python3 skills/lead-form-check/scripts/lead-form-check.py --help
python3 skills/lead-form-check/scripts/lead-form-check.py --demo
```

## Order of work

1. Read this file, run `--demo` to confirm the script is in place.
2. Collect the input exactly as the user described it.
3. Run the script, show the result, explain the key fields.
4. Ask one or two clarifying questions instead of inventing missing data.

## Limits

- Offline, Python 3.12 standard library only. No external APIs, no secrets.
