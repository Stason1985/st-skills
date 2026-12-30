# Subtitle SRT — subtitle fixer

Checks and fixes SRT subtitles: finds overlaps, gaps, long and fast cues, shifts timings, splits long text and converts to WebVTT.

## Features

- разбор SRT: номера, таймкоды, текст реплики
- проверка: пустые реплики, перекрытия, паузы, длина текста и скорость чтения
- сдвиг таймкодов на любое число секунд
- разбивка длинных реплик по словам с ограничением по длительности
- конвертация в WebVTT и выгрузка в файл

## Install

```bash
npm install -g @szhmi/subtitle-srt-spru
subtitle-srt-spru --help
```

See [INSTALL.md](INSTALL.md) for details.

## Usage

```bash
python3 scripts/subtitle_srt.py --file subs.srt --check
```
```bash
python3 scripts/subtitle_srt.py --file subs.srt --shift 1.5 --out fixed.srt
```
```bash
python3 scripts/subtitle_srt.py --file subs.srt --to-vtt --out subs.vtt
```

Runs fully offline, Python 3.12 standard library only, no API keys, no network.

## Contents

- `SKILL.md` — skill description and use cases;
- `SKILL.en.md` — English version;
- `scripts/subtitle_srt.py` — working script;
- `examples/demo.md` — example input and output;
- `server.json` — MCP manifest.

## Exit codes

0 — success; 1 — input error; 2 — problems found.

## License

MIT, see `LICENSE`.
