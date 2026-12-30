# data-dictionary — пример

## Демо без своих файлов

```bash
python3 scripts/data_dictionary.py --demo
```

Скрипт печатает детерминированный пример и завершается с кодом 0.

## Работа на своих данных

```bash
python3 scripts/data_dictionary.py --input data.csv
```
```bash
python3 scripts/data_dictionary.py --input data.csv --json
```
```bash
python3 scripts/data_dictionary.py --input data.csv --out dict.json
```

## Самопроверка

```bash
python3 scripts/data_dictionary.py --self-test
```

Ожидаемый вывод: строка `PASS N/N` и код выхода 0.

Скрипт работает офлайн, только со стандартной библиотекой Python 3.12.
