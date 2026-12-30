# Демо: Lead Score — оценка лидов

## Запуск

```bash
python3 scripts/lead_score.py --demo
```

Скрипт печатает демонстрационный разбор: обработанный вход, найденные
соответствия или замечания и итоговый результат. Сеть не используется.

## Пример данных

Пример входных данных и описание формата — в `SKILL.md`
и в разделе «Пример данных» этого файла.

## Реальный запуск

```bash
python3 scripts/lead_score.py --leads leads.json
```
```bash
python3 scripts/lead_score.py --leads leads.json --out priority.md
```
```bash
python3 scripts/lead_score.py --demo
```

## Код выхода

0 — успех; 2 — есть горячие лиды; 1 — ошибка ввода
