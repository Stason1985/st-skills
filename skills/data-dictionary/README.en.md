# Data Dictionary — CSV data dictionary

Builds a data dictionary for a CSV: column types, range and average, missing values, uniqueness and most frequent values.

## Features

- определение типа колонки: int, float, money, date, bool, text
- минимум, максимум, среднее по числовым колонкам
- доля и количество пропусков, число уникальных значений
- частые значения и список пустых колонок
- вывод в JSON и запись в файл

## Install

```bash
npm install -g @szhmi/data-dictionary-spru
data-dictionary-spru --help
```

See [INSTALL.md](INSTALL.md) for details.

## Usage

```bash
python3 scripts/data_dictionary.py --input data.csv
```
```bash
python3 scripts/data_dictionary.py --input data.csv --json
```
```bash
python3 scripts/data_dictionary.py --input data.csv --out dict.json
```

Runs fully offline, Python 3.12 standard library only, no API keys, no network.

## Contents

- `SKILL.md` — skill description and use cases;
- `SKILL.en.md` — English version;
- `scripts/data_dictionary.py` — working script;
- `examples/demo.md` — example input and output;
- `server.json` — MCP manifest.

## Exit codes

0 — success; 1 — input error; 2 — problems found.

## License

MIT, see `LICENSE`.
