# Демо: Thumbnail Plan — план обложек

## Запуск

```bash
python3 scripts/thumbnail_plan.py --demo
```

Скрипт печатает демонстрационный разбор: обработанный вход, найденные
соответствия или замечания и итоговый результат. Сеть не используется.

## Пример данных

Пример входных данных и описание формата — в `SKILL.md`
и в разделе «Пример данных» этого файла.

## Реальный запуск

```bash
python3 scripts/thumbnail_plan.py --file reel.json
```
```bash
python3 scripts/thumbnail_plan.py --file reel.json --out plan.md
```
```bash
python3 scripts/thumbnail_plan.py --demo
```

## Код выхода

0 — план без замечаний; 2 — есть замечания к плану; 1 — ошибка ввода
