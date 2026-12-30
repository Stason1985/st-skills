# Демо: Unit Economics — юнит-экономика

## Запуск

```bash
python3 scripts/unit_economics.py --demo
```

Скрипт печатает демонстрационный разбор: обработанный вход, найденные
соответствия или замечания и итоговый результат. Сеть не используется.

## Пример данных

Пример входных данных и описание формата — в `SKILL.md`
и в разделе «Пример данных» этого файла.

## Реальный запуск

```bash
python3 scripts/unit_economics.py --price 8900000 --cost 6500000 --commission 3 --months 12
```
```bash
python3 scripts/unit_economics.py --file model.json --out economics.md
```
```bash
python3 scripts/unit_economics.py --demo
```

## Код выхода

0 — успех; 2 — расчёт посчитан, но есть предупреждения по вводным; 1 — ошибка ввода
