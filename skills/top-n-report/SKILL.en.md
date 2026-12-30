---
name: top-n-report
description: Produces a top-N report from CSV: leaders by metric, shares, cumulative contribution and the rest outside the top. Use it in the "Данные и аналитика" block for the "Top N Report — top performers report" task on local files.
license: MIT
---

# Top N Report — top performers report

## When to use

- a task from the "Данные и аналитика" block: top n report — top performers report;
- the input is a local file, no network or API keys needed;
- you need a clear report and an exit code, not a black box.

## Usage

```bash
python3 scripts/top_n_report.py --input data.csv --metric revenue --group-by region --top 10
```
```bash
python3 scripts/top_n_report.py --input data.csv --metric revenue --top 5 --json
```
```bash
python3 scripts/top_n_report.py --input data.csv --metric revenue --out top.md
```

```bash
python3 scripts/top_n_report.py --demo
```

```bash
python3 scripts/top_n_report.py --self-test
```

## What it does

- суммирование метрики по группам
- доля и накопительная доля по каждой позиции
- сумма и доля вне топа
- учёт строк без числового значения
- вывод в JSON и запись в файл

## Exit codes

- `0` — success, output produced;
- `1` — input error (missing file, wrong arguments);
- `2` — problems found in the data or input (depends on the skill).

## Limitations

- Без группировки все строки сводятся в одну позицию.
- Метрика должна быть числовой, остальные строки пропускаются.
- Файлы только локальные.
