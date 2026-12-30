---
name: meeting-agenda
description: Builds a timed meeting agenda: items, minutes each, inserted breaks, total time budget and overflow checks. Works offline, Python 3.12 standard library only.
license: MIT
---

# Meeting Agenda — timed agenda

## When to use

- builds a timed meeting agenda: items, minutes each, inserted breaks, total time budget and overflow checks.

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

## What it does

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

## Exit codes

0 — success; 1 — input error (file not found or wrong options); 2 — violations or overflow, when the skill checks them.

## Limitations

- Python 3.12 standard library only
- Runs offline, no network, no API keys
- Text analysis is statistical, no language model call

## Example data

See `examples/demo.md`.
