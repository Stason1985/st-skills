# Meeting Agenda — timed agenda

Builds a timed meeting agenda: items, minutes each, inserted breaks, total time budget and overflow checks.

## Features

- `-h, --help            show this help message and exit`
- `--input INPUT, -i INPUT`
- `--start START         время начала ЧЧ:ММ`
- `--break-after BREAK_AFTER`
- `--break-minutes BREAK_MINUTES`
- `--limit LIMIT         лимит общего времени, мин`
- `--out OUT             файл для повестки`
- `--json`
- `--demo`
- `--self-test`

## Install

```bash
npm install -g @szhmi/meeting-agenda-spru
meeting-agenda-spru --help
```

See `INSTALL.md` for details.

## Usage

```bash
python3 scripts/meeting_agenda.py --input agenda.csv --start 10:00
```
```bash
python3 scripts/meeting_agenda.py --input agenda.csv --break-after 3 --break-minutes 10 --limit 60
```
```bash
python3 scripts/meeting_agenda.py --demo
```

Runs fully offline, Python 3.12 standard library only, no API keys, no network.

## Contents

- `SKILL.md` — skill description and use cases;
- `SKILL.en.md` — English version;
- `scripts/meeting_agenda.py` — working script;
- `examples/demo.md` — input/output example;
- `server.json` — MCP manifest.

## License

MIT, see [LICENSE](LICENSE).
