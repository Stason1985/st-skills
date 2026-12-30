---
name: decision-log
description: "-h, --help show this help message and exit. Применяй, когда ведёт журнал решений в JSONL: контекст, варианты, решение, владелец и дата; показывает историю по ключу и находит конфликтующие записи. Keywords: решения, журнал решений, протокол."
license: MIT
---

# Decision Log — журнал решений

## Когда применять

- ведёт журнал решений в JSONL: контекст, варианты, решение, владелец и дата; показывает историю по ключу и находит конфликтующие записи.

## Как использовать

```bash
python3 scripts/decision_log.py --log decisions.jsonl --key pricing
```
```bash
python3 scripts/decision_log.py --log decisions.jsonl --list --json
```
```bash
python3 scripts/decision_log.py --demo
```

## Что делает

- `-h, --help            show this help message and exit`
- `--log LOG, -l LOG     файл журнала`
- `--key KEY, -k KEY     ключ решения`
- `--context CONTEXT     контекст`
- `--option OPTION       вариант (можно повторять)`
- `--decision DECISION, -d DECISION`
- `--owner OWNER, -o OWNER`
- `--date DATE           дата в формате ГГГГ-ММ-ДД`
- `--list                показать все записи`
- `--json`
- `--demo`
- `--self-test`

## Код выхода

0 — успех; 1 — ошибка ввода (файл не найден или неверные параметры); 2 — нарушения или переполнение, если навык их проверяет.

## Ограничения

- Только стандартная библиотека Python 3.12
- Работает офлайн, без сети и API-ключей
- Текстовый анализ — статистический, без вызова языковой модели

## Пример данных

См. `examples/demo.md`.
