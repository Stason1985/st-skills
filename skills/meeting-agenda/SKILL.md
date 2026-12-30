---
name: meeting-agenda
description: "-h, --help show this help message and exit. Применяй, когда собирает таймингованную повестку встречи: пункты, минуты на каждый, вставки перерывов, общий бюджет времени и проверка переполнения. Keywords: повестка, план встречи, совещание."
license: MIT
---

# Meeting Agenda — повестка встречи

## Когда применять

- собирает таймингованную повестку встречи: пункты, минуты на каждый, вставки перерывов, общий бюджет времени и проверка переполнения.

## Как использовать

```bash
python3 scripts/meeting_agenda.py --input agenda.csv --start 10:00
```
```bash
python3 scripts/meeting_agenda.py --input agenda.csv --break-after 3 --break-minutes 10 --limit 60
```
```bash
python3 scripts/meeting_agenda.py --demo
```

## Что делает

- `-h, --help            show this help message and exit`
- `--input INPUT, -i INPUT`
- `--start START         время начала ЧЧ:ММ`
- `--break-after BREAK_AFTER`
- `--break-minutes BREAK_MINUTES`
- `--limit LIMIT         лимит общего времени, мин`
- `--out OUT             файл для повестки`
- `--json`
- `--demo`
- `--self-test`

## Код выхода

0 — успех; 1 — ошибка ввода (файл не найден или неверные параметры); 2 — нарушения или переполнение, если навык их проверяет.

## Ограничения

- Только стандартная библиотека Python 3.12
- Работает офлайн, без сети и API-ключей
- Текстовый анализ — статистический, без вызова языковой модели

## Пример данных

См. `examples/demo.md`.
