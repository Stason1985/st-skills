# Демо: Fact Check Lite — проверка фактов

## Запуск

```bash
python3 scripts/fact_check_lite.py --demo
```

Скрипт печатает демонстрационный разбор: обработанный вход, найденные
соответствия или замечания и итоговый результат. Сеть не используется.

## Пример данных

Пример входных данных и описание формата — в `SKILL.md`
и в разделе «Пример данных» этого файла.

## Реальный запуск

```bash
python3 scripts/fact_check_lite.py --text article.txt --sources source.txt
```
```bash
python3 scripts/fact_check_lite.py --text article.txt --out report.md
```
```bash
python3 scripts/fact_check_lite.py --demo
```

## Код выхода

0 — замечаний нет; 2 — найдены замечания; 1 — ошибка ввода
