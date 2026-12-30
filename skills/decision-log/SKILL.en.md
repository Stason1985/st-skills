---
name: decision-log
description: Keeps a JSONL decision log: context, options, decision, owner and date; shows history per key and finds conflicting entries. Works offline, Python 3.12 standard library only.
license: MIT
---

# Decision Log — decision log

## When to use

- keeps a JSONL decision log: context, options, decision, owner and date; shows history per key and finds conflicting entries.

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

## What it does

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

## Exit codes

0 — success; 1 — input error (file not found or wrong options); 2 — violations or overflow, when the skill checks them.

## Limitations

- Python 3.12 standard library only
- Runs offline, no network, no API keys
- Text analysis is statistical, no language model call

## Example data

See `examples/demo.md`.
