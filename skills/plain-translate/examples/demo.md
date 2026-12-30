# Демо: Plain Translate — простым языком

## Запуск

```bash
python3 scripts/plain_translate.py --demo
```

Скрипт печатает демонстрационный разбор: обработанный вход, найденные находки и итог.
Сеть не используется.

## Примеры запуска

```bash
python3 scripts/plain_translate.py --text doc.md
```
```bash
python3 scripts/plain_translate.py --text doc.md --level 3 --max-sentence 15 --out simple.md
```
```bash
python3 scripts/plain_translate.py --demo
```

## Пример входных данных

Описание формата входа — в разделе «Как использовать» файла `SKILL.md`
и в `--help` скрипта.

## Код выхода

0 — успех; 1 — ошибка ввода; 2 — нарушения или переполнение, если навык их проверяет.
