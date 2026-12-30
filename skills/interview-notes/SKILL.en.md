---
name: interview-notes
description: Parses a raw interview transcript into questions and answers, pulls quotes, commitments and action items, and lists follow-up questions. Works offline, Python 3.12 standard library only.
license: MIT
---

# Interview Notes — interview notes

## When to use

- parses a raw interview transcript into questions and answers, pulls quotes, commitments and action items, and lists follow-up questions.

## Usage

```bash
python3 scripts/interview_notes.py --text interview.txt
```
```bash
python3 scripts/interview_notes.py --text interview.txt --out notes.md
```
```bash
python3 scripts/interview_notes.py --demo
```

## What it does

- `-h, --help     show this help message and exit`
- `--text TEXT    файл с расшифровкой`
- `--input INPUT  синоним --text`
- `--out OUT      файл с конспектом`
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
