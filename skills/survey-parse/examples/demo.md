# survey-parse — пример

## Вход

```bash
python3 scripts/survey_parse.py --file answers.csv --out normalized.csv
python3 scripts/survey_parse.py --file answers.jsonl --json
```

## Демо

```bash
python3 scripts/survey_parse.py --demo
```

Скрипт работает офлайн, только со стандартной библиотекой Python 3.12.

## Самопроверка

```bash
python3 scripts/survey_parse.py --self-test
```

Ожидаемый вывод: `PASS N/N` и код выхода 0.
