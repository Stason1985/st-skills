# SVG Icon Gen — SVG icon generator

Generates simple SVG icons: circle, square, triangle, star, arrow, diamond, line and bolt, with fill, stroke, radius and background.

## Features

- 8 базовых фигур
- размер иконки, viewBox, заливка, обводка и её толщина
- скругление углов и необязательный фон
- проверка результата парсером XML
- вывод в stdout или запись в файл

## Install

```bash
npm install -g @szhmi/svg-icon-gen-spru
svg-icon-gen-spru --help
```

See [INSTALL.md](INSTALL.md) for details.

## Usage

```bash
python3 scripts/svg_icon_gen.py --shape circle --size 64 --out icon.svg
```
```bash
python3 scripts/svg_icon_gen.py --shape arrow --fill '#f5c518' --stroke '#111111'
```
```bash
python3 scripts/svg_icon_gen.py --list-shapes
```

Runs fully offline, Python 3.12 standard library only, no API keys, no network.

## Contents

- `SKILL.md` — skill description and use cases;
- `SKILL.en.md` — English version;
- `scripts/svg_icon_gen.py` — working script;
- `examples/demo.md` — example input and output;
- `server.json` — MCP manifest.

## Exit codes

0 — success; 1 — input error; 2 — problems found.

## License

MIT, see `LICENSE`.
