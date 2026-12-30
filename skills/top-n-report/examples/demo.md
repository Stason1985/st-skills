# top-n-report — пример

## Демо без своих файлов

```bash
python3 scripts/top_n_report.py --demo
```

Скрипт печатает детерминированный пример и завершается с кодом 0.

## Работа на своих данных

```bash
python3 scripts/top_n_report.py --input data.csv --metric revenue --group-by region --top 10
```
```bash
python3 scripts/top_n_report.py --input data.csv --metric revenue --top 5 --json
```
```bash
python3 scripts/top_n_report.py --input data.csv --metric revenue --out top.md
```

## Самопроверка

```bash
python3 scripts/top_n_report.py --self-test
```

Ожидаемый вывод: строка `PASS N/N` и код выхода 0.

Скрипт работает офлайн, только со стандартной библиотекой Python 3.12.
