# Демо: Metric Defs — словарь метрик

## Запуск

```bash
python3 scripts/metric_defs.py --demo
```

Скрипт печатает демонстрационный разбор: обработанный вход, найденные
соответствия или замечания и итоговый результат. Сеть не используется.

## Пример данных

Пример входных данных и описание формата — в `SKILL.md`
и в разделе «Пример данных» этого файла.

## Реальный запуск

```bash
python3 scripts/metric_defs.py --file data.csv
```
```bash
python3 scripts/metric_defs.py --file data.csv --out metrics.md
```
```bash
python3 scripts/metric_defs.py --demo
```

## Код выхода

0 — успех; 2 — в файле нет колонок; 1 — ошибка ввода
