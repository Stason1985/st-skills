# Expense Categorize — expense categorizer

Sorts CSV expenses into categories by keyword rules, totals by category, flags uncategorized rows and prints a report.

## Features

- `-h, --help            show this help message and exit`
- `--input INPUT, -i INPUT`
- `--rules RULES         JSON с правилами категорий`
- `--out OUT             файл для отчёта`
- `--json`
- `--demo`
- `--self-test`

## Install

```bash
npm install -g @szhmi/expense-categorize-spru
expense-categorize-spru --help
```

See `INSTALL.md` for details.

## Usage

```bash
python3 scripts/expense_categorize.py --input expenses.csv
```
```bash
python3 scripts/expense_categorize.py --input expenses.csv --rules rules.json --json
```
```bash
python3 scripts/expense_categorize.py --demo
```

Runs fully offline, Python 3.12 standard library only, no API keys, no network.

## Contents

- `SKILL.md` — skill description and use cases;
- `SKILL.en.md` — English version;
- `scripts/expense_categorize.py` — working script;
- `examples/demo.md` — input/output example;
- `server.json` — MCP manifest.

## License

MIT, see [LICENSE](LICENSE).
