# Interview Notes — interview notes

Parses a raw interview transcript into questions and answers, pulls quotes, commitments and action items, and lists follow-up questions.

## Features

- `-h, --help     show this help message and exit`
- `--text TEXT    файл с расшифровкой`
- `--input INPUT  синоним --text`
- `--out OUT      файл с конспектом`
- `--json`
- `--demo`
- `--self-test`

## Install

```bash
npm install -g @szhmi/interview-notes-spru
interview-notes-spru --help
```

See `INSTALL.md` for details.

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

Runs fully offline, Python 3.12 standard library only, no API keys, no network.

## Contents

- `SKILL.md` — skill description and use cases;
- `SKILL.en.md` — English version;
- `scripts/interview_notes.py` — working script;
- `examples/demo.md` — input/output example;
- `server.json` — MCP manifest.

## License

MIT, see [LICENSE](LICENSE).
