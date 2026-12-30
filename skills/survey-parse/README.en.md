# Разбор анкет — survey-parse

S.T. skill from the "Данные и аналитика" block (data).

Разбирает анкеты из CSV или JSONL: нормализует ответы (да/нет, 1/0, свободный текст), считает доли ответов и собирает сводку по вопросам.

## Features

- чтение CSV (заголовки в первой строке) и JSONL
- нормализация булевых ответов в единый вид
- сводка по каждому вопросу: число ответов, топ-значений, доля «да»
- выгрузка нормализованной таблицы в CSV
- отметка пустых и некорректных ответов

## Install

```bash
cp -r survey-parse ~/.agents/skills/
python3 survey-parse/scripts/survey_parse.py --self-test
```

## Examples

```bash
python3 scripts/survey_parse.py --file answers.csv --out normalized.csv
python3 scripts/survey_parse.py --file answers.jsonl --json
```

## License

MIT
