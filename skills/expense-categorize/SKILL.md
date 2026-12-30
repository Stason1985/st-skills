---
name: expense-categorize
description: "-h, --help show this help message and exit. Применяй, когда разносит расходы из CSV по категориям по правилам-ключам, суммирует по категориям, отмечает нераспознанные строки и даёт отчёт. Keywords: расходы, категории, траты, учёт."
license: MIT
---

# Expense Categorize — разбор расходов

## Когда применять

- разносит расходы из CSV по категориям по правилам-ключам, суммирует по категориям, отмечает нераспознанные строки и даёт отчёт.

## Как использовать

```bash
python3 scripts/expense_categorize.py --input expenses.csv
```
```bash
python3 scripts/expense_categorize.py --input expenses.csv --rules rules.json --json
```
```bash
python3 scripts/expense_categorize.py --demo
```

## Что делает

- `-h, --help            show this help message and exit`
- `--input INPUT, -i INPUT`
- `--rules RULES         JSON с правилами категорий`
- `--out OUT             файл для отчёта`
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
