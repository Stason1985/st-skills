# forecast-simple — пример

## Демо без своих файлов

```bash
python3 scripts/forecast_simple.py --demo
```

Скрипт печатает детерминированный пример и завершается с кодом 0.

## Работа на своих данных

```bash
python3 scripts/forecast_simple.py --input data.csv --column revenue --periods 3
```
```bash
python3 scripts/forecast_simple.py --input data.csv --column revenue --method moving --window 3 --json
```
```bash
python3 scripts/forecast_simple.py --input data.csv --column revenue --out forecast.json
```

## Самопроверка

```bash
python3 scripts/forecast_simple.py --self-test
```

Ожидаемый вывод: строка `PASS N/N` и код выхода 0.

Скрипт работает офлайн, только со стандартной библиотекой Python 3.12.
