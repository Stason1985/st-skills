# Log Parser — log file analyzer

Parses a text log: ERROR/WARN/INFO levels, frequent messages, hourly and daily timeline, filters by level and text.

## Features

- извлечение времени и уровня из строки лога
- подсчёт строк по уровням, отдельно считаются ERROR и FATAL
- частые сообщения с нормализацией чисел и id
- таймлайн по часам или по дням
- фильтры: по уровню, по подстроке, только ошибки

## Install

```bash
npm install -g @szhmi/log-parser-spru
log-parser-spru --help
```

See [INSTALL.md](INSTALL.md) for details.

## Usage

```bash
python3 scripts/log_parser.py --file app.log
```
```bash
python3 scripts/log_parser.py --file app.log --errors-only --top 10
```
```bash
python3 scripts/log_parser.py --file app.log --timeline day --json
```

Runs fully offline, Python 3.12 standard library only, no API keys, no network.

## Contents

- `SKILL.md` — skill description and use cases;
- `SKILL.en.md` — English version;
- `scripts/log_parser.py` — working script;
- `examples/demo.md` — example input and output;
- `server.json` — MCP manifest.

## Exit codes

0 — success; 1 — input error; 2 — problems found.

## License

MIT, see `LICENSE`.
