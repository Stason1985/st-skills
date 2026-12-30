# Сводная таблица из CSV

Собирает сводную таблицу (pivot) из CSV: строки, столбцы, агрегация sum/count/avg/min/max, итоги и top-N строк.

## Возможности

- агрегации: sum, count, avg, min, max
- строки и столбцы задаются любыми колонками CSV
- итоги по строкам, по столбцам и общий итог
- top-N строк по итогу
- вывод в JSON

## Установка

```bash
npm install -g @szhmi/pivot-lite-spru
pivot-lite-spru --help
```

Подробности — в [INSTALL.md](INSTALL.md).

## Использование

```bash
python3 scripts/pivot_lite.py --input data.csv --rows region --values revenue --agg sum
```
```bash
python3 scripts/pivot_lite.py --input data.csv --rows region --cols quarter --values revenue --top 5
```
```bash
python3 scripts/pivot_lite.py --input data.csv --rows region --values revenue --json
```

Навык работает офлайн, только стандартная библиотека Python 3.12, без API-ключей и сети.

## Состав

- `SKILL.md` — описание навыка и сценарии применения;
- `SKILL.en.md` — английская версия;
- `scripts/pivot_lite.py` — рабочий скрипт;
- `examples/demo.md` — пример входа и выхода;
- `server.json` — манифест MCP.

## Код выхода

0 — успех; 1 — ошибка ввода; 2 — найдены проблемы.

## Лицензия

MIT, файл `LICENSE`.
