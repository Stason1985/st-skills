# Формулы в XLSX — xlsx-formulas

S.T. skill from the "Документы и отчёты" block (docs).

Создаёт XLSX-файл с таблицей, итоговыми строками и формулами без внешних библиотек и проверяет, что формулы в книге считаются логически.

## Features

- запись .xlsx средствами стандартной библиотеки (zipfile + XML)
- лист с данными из CSV
- формулы SUM, AVERAGE, MIN, MAX, IF
- выгрузка списка формул книги для проверки
- разбор формул и проверка ссылок на диапазоны

## Install

```bash
cp -r xlsx-formulas ~/.agents/skills/
python3 xlsx-formulas/scripts/xlsx_formulas.py --self-test
```

## Examples

```bash
python3 scripts/xlsx_formulas.py --input data.csv --out book.xlsx
python3 scripts/xlsx_formulas.py --input data.csv --out book.xlsx --check
```

## License

MIT
