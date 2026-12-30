# Pivot Lite — pivot table from CSV

Builds a pivot table from CSV: rows, columns, sum/count/avg/min/max aggregation, totals and top-N rows.

## Features

- агрегации: sum, count, avg, min, max
- строки и столбцы задаются любыми колонками CSV
- итоги по строкам, по столбцам и общий итог
- top-N строк по итогу
- вывод в JSON

## Install

```bash
npm install -g @szhmi/pivot-lite-spru
pivot-lite-spru --help
```

See [INSTALL.md](INSTALL.md) for details.

## Usage

```bash
python3 scripts/pivot_lite.py --input data.csv --rows region --values revenue --agg sum
```
```bash
python3 scripts/pivot_lite.py --input data.csv --rows region --cols quarter --values revenue --top 5
```
```bash
python3 scripts/pivot_lite.py --input data.csv --rows region --values revenue --json
```

Runs fully offline, Python 3.12 standard library only, no API keys, no network.

## Contents

- `SKILL.md` — skill description and use cases;
- `SKILL.en.md` — English version;
- `scripts/pivot_lite.py` — working script;
- `examples/demo.md` — example input and output;
- `server.json` — MCP manifest.

## Exit codes

0 — success; 1 — input error; 2 — problems found.

## License

MIT, see `LICENSE`.
