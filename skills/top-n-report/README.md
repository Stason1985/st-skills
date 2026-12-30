# Отчёт топ-N

Делает отчёт «топ-N» по CSV: лидеры по метрике, доли, накопительный вклад и сумма вне топа.

## Возможности

- суммирование метрики по группам
- доля и накопительная доля по каждой позиции
- сумма и доля вне топа
- учёт строк без числового значения
- вывод в JSON и запись в файл

## Установка

```bash
npm install -g @szhmi/top-n-report-spru
top-n-report-spru --help
```

Подробности — в [INSTALL.md](INSTALL.md).

## Использование

```bash
python3 scripts/top_n_report.py --input data.csv --metric revenue --group-by region --top 10
```
```bash
python3 scripts/top_n_report.py --input data.csv --metric revenue --top 5 --json
```
```bash
python3 scripts/top_n_report.py --input data.csv --metric revenue --out top.md
```

Навык работает офлайн, только стандартная библиотека Python 3.12, без API-ключей и сети.

## Состав

- `SKILL.md` — описание навыка и сценарии применения;
- `SKILL.en.md` — английская версия;
- `scripts/top_n_report.py` — рабочий скрипт;
- `examples/demo.md` — пример входа и выхода;
- `server.json` — манифест MCP.

## Код выхода

0 — успех; 1 — ошибка ввода; 2 — найдены проблемы.

## Лицензия

MIT, файл `LICENSE`.
