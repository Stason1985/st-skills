---
name: budget-check
description: Сравнивает план и факт по бюджету из CSV: отклонения по статьям, итоги, перерасход и недобор, отчёт в Markdown. Работает офлайн, только стандартная библиотека Python 3.12.
license: MIT
---

# Budget Check — сверка бюджета

## Когда применять

- сравнивает план и факт по бюджету из CSV: отклонения по статьям, итоги, перерасход и недобор, отчёт в Markdown.

## Как использовать

```bash
python3 scripts/budget_check.py --input budget.csv --tolerance 5
```
```bash
python3 scripts/budget_check.py --input budget.csv --json --out report.json
```
```bash
python3 scripts/budget_check.py --demo
```

## Что делает

- `-h, --help            show this help message and exit`
- `--input INPUT, -i INPUT`
- `--tolerance TOLERANCE, -t TOLERANCE`
- `--json`
- `--out OUT             файл для отчёта`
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
