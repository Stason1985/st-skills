# anomaly-scan — пример

## Вход

```bash
python3 scripts/anomaly_scan.py --file data.csv --out suspicious.csv
python3 scripts/anomaly_scan.py --file data.csv --json
```

## Демо

```bash
python3 scripts/anomaly_scan.py --demo
```

Скрипт работает офлайн, только со стандартной библиотекой Python 3.12.

## Самопроверка

```bash
python3 scripts/anomaly_scan.py --self-test
```

Ожидаемый вывод: `PASS N/N` и код выхода 0.
