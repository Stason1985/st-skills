# Разбор анкет — survey-parse

Навык S.T. из блока «Данные и аналитика» (data).

Разбирает анкеты из CSV или JSONL: нормализует ответы (да/нет, 1/0, свободный текст), считает доли ответов и собирает сводку по вопросам.

## Возможности

- чтение CSV (заголовки в первой строке) и JSONL
- нормализация булевых ответов в единый вид
- сводка по каждому вопросу: число ответов, топ-значений, доля «да»
- выгрузка нормализованной таблицы в CSV
- отметка пустых и некорректных ответов

## Установка

```bash
cp -r survey-parse ~/.agents/skills/
python3 survey-parse/scripts/survey_parse.py --self-test
```

## Примеры

```bash
python3 scripts/survey_parse.py --file answers.csv --out normalized.csv
python3 scripts/survey_parse.py --file answers.jsonl --json
```

## Документы

- `SKILL.md` — описание навыка для агента
- `scripts/survey_parse.py` — рабочий скрипт (Python 3.12, только стандартная библиотека)
- `examples/demo.md` — пример входа и выхода
- `INSTALL.md` — установка и запуск

## Лицензия

MIT
