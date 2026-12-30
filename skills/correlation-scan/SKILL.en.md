---
name: correlation-scan
description: Finds related numeric columns in a CSV: detects numeric columns, computes the Pearson coefficient for every pair, ranks pairs by strength and drops weak ones by threshold. Prints a link table and writes a report. Use to spot dependencies in a data export. Works offline.
license: MIT
---

# Correlation Scan — CSV correlations

## When to use

- найти взаимосвязанные показатели в выгрузке;
- проверить, влияет ли один столбец на другой;
- подготовить отчёт по корреляциям;

## Usage

```bash
python3 scripts/correlation_scan.py --file data.csv --threshold 0.6
```
```bash
python3 scripts/correlation_scan.py --file data.csv --columns price area --out corr.md
```
```bash
python3 scripts/correlation_scan.py --demo
```

## What it does

- Определяет числовые колонки и отбрасывает текстовые
- Считает коэффициент Пирсона для каждой пары числовых колонок
- Ранжирует пары по модулю корреляции
- Применяет порог сильной связи и минимальное число строк
- Выводит Markdown-таблицу или JSON

## Exit codes

0 — успех; 2 — в файле нет пар числовых колонок; 1 — ошибка ввода

## Limitations

- Только стандартная библиотека Python 3.12
- Работает офлайн, без сети и API-ключей
- Корреляция не означает причинно-следственную связь
