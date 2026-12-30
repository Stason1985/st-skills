# Демо: Correlation Scan — корреляции в CSV

## Запуск

```bash
python3 scripts/correlation_scan.py --demo
```

Скрипт печатает демонстрационный разбор: обработанный вход, найденные
соответствия или замечания и итоговый результат. Сеть не используется.

## Пример данных

Пример входных данных и описание формата — в `SKILL.md`
и в разделе «Пример данных» этого файла.

## Реальный запуск

```bash
python3 scripts/correlation_scan.py --file data.csv --threshold 0.6
```
```bash
python3 scripts/correlation_scan.py --file data.csv --columns price area --out corr.md
```
```bash
python3 scripts/correlation_scan.py --demo
```

## Код выхода

0 — успех; 2 — в файле нет пар числовых колонок; 1 — ошибка ввода
