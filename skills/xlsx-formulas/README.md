# Формулы в XLSX — xlsx-formulas

Навык S.T. из блока «Документы и отчёты» (docs).

Создаёт XLSX-файл с таблицей, итоговыми строками и формулами без внешних библиотек и проверяет, что формулы в книге считаются логически.

## Возможности

- запись .xlsx средствами стандартной библиотеки (zipfile + XML)
- лист с данными из CSV
- формулы SUM, AVERAGE, MIN, MAX, IF
- выгрузка списка формул книги для проверки
- разбор формул и проверка ссылок на диапазоны

## Установка

```bash
cp -r xlsx-formulas ~/.agents/skills/
python3 xlsx-formulas/scripts/xlsx_formulas.py --self-test
```

## Примеры

```bash
python3 scripts/xlsx_formulas.py --input data.csv --out book.xlsx
python3 scripts/xlsx_formulas.py --input data.csv --out book.xlsx --check
```

## Документы

- `SKILL.md` — описание навыка для агента
- `scripts/xlsx_formulas.py` — рабочий скрипт (Python 3.12, только стандартная библиотека)
- `examples/demo.md` — пример входа и выхода
- `INSTALL.md` — установка и запуск

## Лицензия

MIT
