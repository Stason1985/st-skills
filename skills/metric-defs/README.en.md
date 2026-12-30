# Metric Defs — metric dictionary

Parses a CSV table and proposes a metric dictionary: detects each column type (dates, money, percentages, numbers, flags, identifiers, text), counts missing, unique, min, max and average values, and suggests a metric name, aggregation and formula. Use before building reports. Works offline.

## Features

- Классифицирует колонки: даты, деньги, проценты, числа, флаги, идентификаторы, текст
- Считает пропуски, уникальные значения, минимум, максимум и среднее
- Предлагает имя метрики, агрегацию (сумма, среднее, максимум) и формулу
- Отмечает колонки, где тип данных стоит проверить
- Выводит Markdown-словарь или JSON

## Install

Copy the skill folder and run the script:

```bash
python3 scripts/metric_defs.py --demo
```

See `INSTALL.md` for details.

## Usage

```bash
python3 scripts/metric_defs.py --file data.csv
```
```bash
python3 scripts/metric_defs.py --file data.csv --out metrics.md
```
```bash
python3 scripts/metric_defs.py --demo
```

## Exit codes

0 — успех; 2 — в файле нет колонок; 1 — ошибка ввода

## License

MIT. See `LICENSE`.
