# Top N Report — top performers report

Produces a top-N report from CSV: leaders by metric, shares, cumulative contribution and the rest outside the top.

## Features

- суммирование метрики по группам
- доля и накопительная доля по каждой позиции
- сумма и доля вне топа
- учёт строк без числового значения
- вывод в JSON и запись в файл

## Install

```bash
npm install -g @szhmi/top-n-report-spru
top-n-report-spru --help
```

See [INSTALL.md](INSTALL.md) for details.

## Usage

```bash
python3 scripts/top_n_report.py --input data.csv --metric revenue --group-by region --top 10
```
```bash
python3 scripts/top_n_report.py --input data.csv --metric revenue --top 5 --json
```
```bash
python3 scripts/top_n_report.py --input data.csv --metric revenue --out top.md
```

Runs fully offline, Python 3.12 standard library only, no API keys, no network.

## Contents

- `SKILL.md` — skill description and use cases;
- `SKILL.en.md` — English version;
- `scripts/top_n_report.py` — working script;
- `examples/demo.md` — example input and output;
- `server.json` — MCP manifest.

## Exit codes

0 — success; 1 — input error; 2 — problems found.

## License

MIT, see `LICENSE`.
