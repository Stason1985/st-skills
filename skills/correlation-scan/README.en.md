# Correlation Scan — CSV correlations

Finds related numeric columns in a CSV: detects numeric columns, computes the Pearson coefficient for every pair, ranks pairs by strength and drops weak ones by threshold. Prints a link table and writes a report. Use to spot dependencies in a data export. Works offline.

## Features

- Определяет числовые колонки и отбрасывает текстовые
- Считает коэффициент Пирсона для каждой пары числовых колонок
- Ранжирует пары по модулю корреляции
- Применяет порог сильной связи и минимальное число строк
- Выводит Markdown-таблицу или JSON

## Install

Copy the skill folder and run the script:

```bash
python3 scripts/correlation_scan.py --demo
```

See `INSTALL.md` for details.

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

## Exit codes

0 — успех; 2 — в файле нет пар числовых колонок; 1 — ошибка ввода

## License

MIT. See `LICENSE`.
