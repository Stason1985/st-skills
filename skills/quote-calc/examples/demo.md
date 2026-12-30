# Демо: Quote Calc — смета по прайсу

## Запуск

```bash
python3 scripts/quote_calc.py --demo
```

Скрипт печатает демонстрационный разбор: обработанный вход, найденные
соответствия или замечания и итоговый результат. Сеть не используется.

## Пример данных

Пример входных данных и описание формата — в `SKILL.md`
и в разделе «Пример данных» этого файла.

## Реальный запуск

```bash
python3 scripts/quote_calc.py --price-list price.json --items items.json
```
```bash
python3 scripts/quote_calc.py --price-list price.json --items items.json --discount 10 --vat 20
```
```bash
python3 scripts/quote_calc.py --demo
```

## Код выхода

0 — успех; 2 — есть позиции без цены; 1 — ошибка ввода
