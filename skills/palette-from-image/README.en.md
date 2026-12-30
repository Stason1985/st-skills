# Palette From Image — palette extractor

Extracts a palette from a PNG file: dominant colors, their shares and text variants, with JSON output.

## Features

- собственный декодер PNG (чанки IHDR/IDAT, zlib, фильтры) без внешних библиотек
- квантование цветов и выборка характерных оттенков
- доля каждого цвета в кадре
- вывод в JSON и запись в файл

## Install

```bash
npm install -g @szhmi/palette-from-image-spru
palette-from-image-spru --help
```

See [INSTALL.md](INSTALL.md) for details.

## Usage

```bash
python3 scripts/palette_from_image.py --input photo.png --colors 6
```
```bash
python3 scripts/palette_from_image.py --input photo.png --colors 4 --json
```
```bash
python3 scripts/palette_from_image.py --input photo.png --colors 6 --out palette.json
```

Runs fully offline, Python 3.12 standard library only, no API keys, no network.

## Contents

- `SKILL.md` — skill description and use cases;
- `SKILL.en.md` — English version;
- `scripts/palette_from_image.py` — working script;
- `examples/demo.md` — example input and output;
- `server.json` — MCP manifest.

## Exit codes

0 — success; 1 — input error; 2 — problems found.

## License

MIT, see `LICENSE`.
