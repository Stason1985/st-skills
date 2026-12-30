# log-parser — пример

## Демо без своих файлов

```bash
python3 scripts/log_parser.py --demo
```

Скрипт печатает детерминированный пример и завершается с кодом 0.

## Работа на своих данных

```bash
python3 scripts/log_parser.py --file app.log
```
```bash
python3 scripts/log_parser.py --file app.log --errors-only --top 10
```
```bash
python3 scripts/log_parser.py --file app.log --timeline day --json
```

## Самопроверка

```bash
python3 scripts/log_parser.py --self-test
```

Ожидаемый вывод: строка `PASS N/N` и код выхода 0.

Скрипт работает офлайн, только со стандартной библиотекой Python 3.12.
