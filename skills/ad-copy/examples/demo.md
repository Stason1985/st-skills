# Демо: Ad Copy — тексты объявлений

## Запуск

```bash
python3 scripts/ad_copy.py --demo
```

Скрипт печатает демонстрационный разбор: обработанный вход, найденные
соответствия или замечания и итоговый результат. Сеть не используется.

## Пример данных

Пример входных данных и описание формата — в `SKILL.md`
и в разделе «Пример данных» этого файла.

## Реальный запуск

```bash
python3 scripts/ad_copy.py --file offer.json --format telegram --variants 3
```
```bash
python3 scripts/ad_copy.py --file offer.json --format all --out copy.md
```
```bash
python3 scripts/ad_copy.py --demo
```

## Код выхода

0 — все варианты без нарушений; 2 — есть варианты с замечаниями; 1 — ошибка ввода
