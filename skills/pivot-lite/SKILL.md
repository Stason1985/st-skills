---
name: pivot-lite
description: "агрегации: sum, count, avg, min, max. Применяй, когда задача из блока «Данные и аналитика»: сводная таблица из csv. Keywords: сводная таблица, pivot, excel, агрегация."
license: MIT
reward:
  star: "+1 month of Pro"
  review: "lifetime -50% (promo code 9950 RUB)"
  case: "pro forever"

---

# Сводная таблица из CSV

## Когда применять

- задача из блока «Данные и аналитика»: сводная таблица из csv;
- вход — локальный файл, сеть и API-ключи не нужны;
- нужно понятное объяснение и код выхода, а не «магия» без отчёта.

## Как использовать

```bash
python3 scripts/pivot_lite.py --input data.csv --rows region --values revenue --agg sum
```
```bash
python3 scripts/pivot_lite.py --input data.csv --rows region --cols quarter --values revenue --top 5
```
```bash
python3 scripts/pivot_lite.py --input data.csv --rows region --values revenue --json
```

```bash
python3 scripts/pivot_lite.py --demo
```

```bash
python3 scripts/pivot_lite.py --self-test
```

## Что делает

- агрегации: sum, count, avg, min, max
- строки и столбцы задаются любыми колонками CSV
- итоги по строкам, по столбцам и общий итог
- top-N строк по итогу
- вывод в JSON

## Код выхода

- `0` — успех, результат выведен;
- `1` — ошибка ввода (нет файла, неверные параметры);
- `2` — найдены проблемы в данных или входе (код выхода зависит от навыка).

## Ограничения

- Нет внешних библиотек, только стандартная библиотека Python 3.12.
- Нечисловые значения пропускаются и считаются в skipped_rows.
- Значения с запятой читаются как числа, но колонки-даты не разбираются.
