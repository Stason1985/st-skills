# Plain Translate — plain language rewrite

Rewrites text in plain language: swaps complex words for simple ones, splits long sentences, removes bureaucratic turns.

## Features

- `-h, --help            show this help message and exit`
- `--text TEXT           файл с исходным текстом`
- `--level {1,2,3}       глубина упрощения (1-3)`
- `--max-sentence MAX_SENTENCE`
- `--out OUT             файл для упрощённого текста`
- `--json`
- `--demo`
- `--self-test`

## Install

```bash
npm install -g @szhmi/plain-translate-spru
plain-translate-spru --help
```

See `INSTALL.md` for details.

## Usage

```bash
python3 scripts/plain_translate.py --text doc.md
```
```bash
python3 scripts/plain_translate.py --text doc.md --level 3 --max-sentence 15 --out simple.md
```
```bash
python3 scripts/plain_translate.py --demo
```

Runs fully offline, Python 3.12 standard library only, no API keys, no network.

## Contents

- `SKILL.md` — skill description and use cases;
- `SKILL.en.md` — English version;
- `scripts/plain_translate.py` — working script;
- `examples/demo.md` — input/output example;
- `server.json` — MCP manifest.

## License

MIT, see [LICENSE](LICENSE).
