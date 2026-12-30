# Демо: Page Speed Checklist — чек-лист скорости

## Запуск

```bash
python3 scripts/page_speed_checklist.py --demo
```

Скрипт печатает демонстрационный разбор: обработанный вход, найденные
соответствия или замечания и итоговый результат. Сеть не используется.

## Пример данных

Пример входных данных и описание формата — в `SKILL.md`
и в разделе «Пример данных» этого файла.

## Реальный запуск

```bash
python3 scripts/page_speed_checklist.py --file page.html
```
```bash
python3 scripts/page_speed_checklist.py --file page.html --out checklist.md
```
```bash
python3 scripts/page_speed_checklist.py --demo
```

## Код выхода

0 — критичных замечаний нет; 2 — есть критичные замечания; 1 — ошибка ввода
