# Decision Log — decision log

Keeps a JSONL decision log: context, options, decision, owner and date; shows history per key and finds conflicting entries.

## Features

- `-h, --help            show this help message and exit`
- `--log LOG, -l LOG     файл журнала`
- `--key KEY, -k KEY     ключ решения`
- `--context CONTEXT     контекст`
- `--option OPTION       вариант (можно повторять)`
- `--decision DECISION, -d DECISION`
- `--owner OWNER, -o OWNER`
- `--date DATE           дата в формате ГГГГ-ММ-ДД`
- `--list                показать все записи`
- `--json`
- `--demo`
- `--self-test`

## Install

```bash
npm install -g @szhmi/decision-log-spru
decision-log-spru --help
```

See `INSTALL.md` for details.

## Usage

```bash
python3 scripts/decision_log.py --log decisions.jsonl --key pricing
```
```bash
python3 scripts/decision_log.py --log decisions.jsonl --list --json
```
```bash
python3 scripts/decision_log.py --demo
```

Runs fully offline, Python 3.12 standard library only, no API keys, no network.

## Contents

- `SKILL.md` — skill description and use cases;
- `SKILL.en.md` — English version;
- `scripts/decision_log.py` — working script;
- `examples/demo.md` — input/output example;
- `server.json` — MCP manifest.

## License

MIT, see [LICENSE](LICENSE).
