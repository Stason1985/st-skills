# Демо: Readability — читаемость

## Запуск

```bash
python3 scripts/readability.py --demo
```

Скрипт печатает демонстрационный разбор: обработанный вход, найденные находки и итог.
Сеть не используется.

## Примеры запуска

```bash
python3 scripts/readability.py --text article.md
```
```bash
python3 scripts/readability.py --text article.md --max-score 60 --json
```
```bash
python3 scripts/readability.py --demo
```

## Пример входных данных

Описание формата входа — в разделе «Как использовать» файла `SKILL.md`
и в `--help` скрипта.

## Код выхода

0 — успех; 1 — ошибка ввода; 2 — нарушения или переполнение, если навык их проверяет.
