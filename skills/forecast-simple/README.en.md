# Forecast Simple — time series forecast

Builds a simple forecast from a numeric CSV series: linear trend, moving average, exponential smoothing, confidence band and backtest error.

## Features

- методы: linear (МНК), moving (скользящее среднее), exp (сглаживание)
- доверительный интервал для линейного тренда
- MAPE на отложенной выборке (последние две точки)
- вывод в JSON и запись в файл

## Install

```bash
npm install -g @szhmi/forecast-simple-spru
forecast-simple-spru --help
```

See [INSTALL.md](INSTALL.md) for details.

## Usage

```bash
python3 scripts/forecast_simple.py --input data.csv --column revenue --periods 3
```
```bash
python3 scripts/forecast_simple.py --input data.csv --column revenue --method moving --window 3 --json
```
```bash
python3 scripts/forecast_simple.py --input data.csv --column revenue --out forecast.json
```

Runs fully offline, Python 3.12 standard library only, no API keys, no network.

## Contents

- `SKILL.md` — skill description and use cases;
- `SKILL.en.md` — English version;
- `scripts/forecast_simple.py` — working script;
- `examples/demo.md` — example input and output;
- `server.json` — MCP manifest.

## Exit codes

0 — success; 1 — input error; 2 — problems found.

## License

MIT, see `LICENSE`.
