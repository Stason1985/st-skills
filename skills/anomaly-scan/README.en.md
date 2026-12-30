# Сканер аномалий — anomaly-scan

S.T. skill from the "Данные и аналитика" block (data).

Ищет аномалии в CSV: выбросы в числовых колонках, редкие значения, пропуски, дубликаты строк и несогласованные форматы.

## Features

- поиск выбросов по межквартильному размаху и по среднему/стандартному отклонению
- подсчёт пропусков и уникальных значений по колонкам
- поиск дубликатов строк
- поиск смешанных форматов дат и чисел в одной колонке
- выгрузка подозрительных строк в отдельный CSV

## Install

```bash
cp -r anomaly-scan ~/.agents/skills/
python3 anomaly-scan/scripts/anomaly_scan.py --self-test
```

## Examples

```bash
python3 scripts/anomaly_scan.py --file data.csv --out suspicious.csv
python3 scripts/anomaly_scan.py --file data.csv --json
```

## License

MIT
