# Quote Card — quote card layout

Prepares a quote card layout: line wrapping for a given width, font size fitting, contrast palette and a render-ready JSON.

## Free, forever

The Free tier is open to everyone, forever — no key, no card. A star and a review are
not a paywall, they are a bonus on top:

| Action | What you get | How it is verified |
|---|---|---|
| ⭐ GitHub star | +1 month of Pro (all skills and recipes) | automatically, in 2 seconds |
| 📝 Catalogue review or a case post | Lifetime at 50 % off — a 9 950 ₽ promo code | manually: link or screenshot |
| 🐛 Case study or bug report | Pro forever | manually: an issue or a public case |

Claim a bonus: https://st-skills.ru/reward/
Repository: https://github.com/Stason1985/st-skills

## Features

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

## Install

```bash
npm install -g @szhmi/quote-card-spru
quote-card-spru --help
```

See `INSTALL.md` for details.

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

Runs fully offline, Python 3.12 standard library only, no API keys, no network.

## Contents

- `SKILL.md` — skill description and use cases;
- `SKILL.en.md` — English version;
- `scripts/quote_card.py` — working script;
- `examples/demo.md` — input/output example;
- `server.json` — MCP manifest.

## License

MIT, see [LICENSE](LICENSE).