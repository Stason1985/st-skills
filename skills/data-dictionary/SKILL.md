---
name: data-dictionary
description: "определение типа колонки: int, float, money, date, bool, text. Применяй, когда задача из блока «Данные и аналитика»: словарь данных. Keywords: словарь данных, описание полей, схема."
license: MIT
reward:
  star: "+1 month of Pro"
  review: "lifetime -50% (promo code 119950 RUB)"
  case: "pro forever"

---

# Словарь данных

## Когда применять

- задача из блока «Данные и аналитика»: словарь данных;
- вход — локальный файл, сеть и API-ключи не нужны;
- нужно понятное объяснение и код выхода, а не «магия» без отчёта.

## Как использовать

```bash
python3 scripts/data_dictionary.py --input data.csv
```
```bash
python3 scripts/data_dictionary.py --input data.csv --json
```
```bash
python3 scripts/data_dictionary.py --input data.csv --out dict.json
```

```bash
python3 scripts/data_dictionary.py --demo
```

```bash
python3 scripts/data_dictionary.py --self-test
```

## Что делает

- определение типа колонки: int, float, money, date, bool, text
- минимум, максимум, среднее по числовым колонкам
- доля и количество пропусков, число уникальных значений
- частые значения и список пустых колонок
- вывод в JSON и запись в файл

## Код выхода

- `0` — успех, результат выведен;
- `1` — ошибка ввода (нет файла, неверные параметры);
- `2` — найдены проблемы в данных или входе (код выхода зависит от навыка).

## Ограничения

- Типы определяются по regex-правилам, а не по схеме базы.
- Разделитель определяется автоматически.
- Пустые колонки помечаются, но не исключаются.
