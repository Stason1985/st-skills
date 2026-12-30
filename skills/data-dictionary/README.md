# Словарь данных

Собирает словарь данных по CSV: тип каждой колонки, диапазон и среднее, пропуски, уникальность и частые значения.

## Возможности

- определение типа колонки: int, float, money, date, bool, text
- минимум, максимум, среднее по числовым колонкам
- доля и количество пропусков, число уникальных значений
- частые значения и список пустых колонок
- вывод в JSON и запись в файл

## Установка

```bash
npm install -g @szhmi/data-dictionary-spru
data-dictionary-spru --help
```

Подробности — в [INSTALL.md](INSTALL.md).

## Использование

```bash
python3 scripts/data_dictionary.py --input data.csv
```
```bash
python3 scripts/data_dictionary.py --input data.csv --json
```
```bash
python3 scripts/data_dictionary.py --input data.csv --out dict.json
```

Навык работает офлайн, только стандартная библиотека Python 3.12, без API-ключей и сети.

## Состав

- `SKILL.md` — описание навыка и сценарии применения;
- `SKILL.en.md` — английская версия;
- `scripts/data_dictionary.py` — рабочий скрипт;
- `examples/demo.md` — пример входа и выхода;
- `server.json` — манифест MCP.

## Код выхода

0 — успех; 1 — ошибка ввода; 2 — найдены проблемы.

## Лицензия

MIT, файл `LICENSE`.
