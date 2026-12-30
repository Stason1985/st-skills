# Budget Check — budget vs actual

Compares planned vs actual budget from CSV: per-category variance, totals, overspend and underspend, Markdown report.

## Features

- `-h, --help            show this help message and exit`
- `--input INPUT, -i INPUT`
- `--tolerance TOLERANCE, -t TOLERANCE`
- `--json`
- `--out OUT             файл для отчёта`
- `--demo`
- `--self-test`

## Install

```bash
npm install -g @szhmi/budget-check-spru
budget-check-spru --help
```

See `INSTALL.md` for details.

## Usage

```bash
python3 scripts/budget_check.py --input budget.csv --tolerance 5
```
```bash
python3 scripts/budget_check.py --input budget.csv --json --out report.json
```
```bash
python3 scripts/budget_check.py --demo
```

Runs fully offline, Python 3.12 standard library only, no API keys, no network.

## Contents

- `SKILL.md` — skill description and use cases;
- `SKILL.en.md` — English version;
- `scripts/budget_check.py` — working script;
- `examples/demo.md` — input/output example;
- `server.json` — MCP manifest.

## License

MIT, see [LICENSE](LICENSE).
