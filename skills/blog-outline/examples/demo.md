# Демо: Blog Outline — каркас статьи

## Запуск

```bash
python3 scripts/blog_outline.py --demo
```

Скрипт печатает демонстрационный разбор: обработанный вход, найденные находки и итог.
Сеть не используется.

## Примеры запуска

```bash
python3 scripts/blog_outline.py --topic «Новостройки» --keywords новостройки,ипотека
```
```bash
python3 scripts/blog_outline.py --topic «ЖК» --sections 5 --json
```
```bash
python3 scripts/blog_outline.py --demo
```

## Пример входных данных

Описание формата входа — в разделе «Как использовать» файла `SKILL.md`
и в `--help` скрипта.

## Код выхода

0 — успех; 1 — ошибка ввода; 2 — нарушения или переполнение, если навык их проверяет.
