---
name: quote-card
description: Prepares a quote card layout: line wrapping for a given width, font size fitting, contrast palette and a render-ready JSON. Works offline, Python 3.12 standard library only.
license: MIT
---

# Quote Card — quote card layout

## When to use

- prepares a quote card layout: line wrapping for a given width, font size fitting, contrast palette and a render-ready JSON.

## Usage

```bash
python3 scripts/quote_card.py --text quote.txt --width 40 --font-size 48
```
```bash
python3 scripts/quote_card.py --text quote.txt --palette yellow --json --out card.json
```
```bash
python3 scripts/quote_card.py --demo
```

## What it does

- `-h, --help            show this help message and exit`
- `--text TEXT           файл с текстом цитаты`
- `--width WIDTH         ширина в символах`
- `--font-size FONT_SIZE`
- `--max-lines MAX_LINES`
- `--palette {light,dark,yellow}`
- `--author AUTHOR       подпись автора`
- `--out OUT             файл для JSON-макета`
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
