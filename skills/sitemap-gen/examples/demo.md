# Демо: Sitemap Gen — карта сайта

## Запуск

```bash
python3 scripts/sitemap_gen.py --demo
```

Скрипт печатает демонстрационный разбор: обработанный вход, найденные
соответствия или замечания и итоговый результат. Сеть не используется.

## Пример данных

Пример входных данных и описание формата — в `SKILL.md`
и в разделе «Пример данных» этого файла.

## Реальный запуск

```bash
python3 scripts/sitemap_gen.py --root ./site --base https://example.ru --out sitemap.xml
```
```bash
python3 scripts/sitemap_gen.py --root ./site --base https://example.ru --json
```
```bash
python3 scripts/sitemap_gen.py --demo
```

## Код выхода

0 — проверки пройдены; 2 — найдены замечания; 1 — ошибка ввода
