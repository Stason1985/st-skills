# FFmpeg Recipe — ffmpeg command builder

Builds ready-to-run ffmpeg commands for common tasks: scale, crop, concat, audio, thumbnail, watermark, subtitles, web video and GIF.

## Features

- задачи: scale, crop, concat, audio, thumbnail, watermark, subtitles, web, gif, reels, trim
- экранирование путей и аргументов
- готовый JSON с командой и параметрами
- вывод команды в stdout или запись в файл

## Install

```bash
npm install -g @szhmi/ffmpeg-recipe-spru
ffmpeg-recipe-spru --help
```

See [INSTALL.md](INSTALL.md) for details.

## Usage

```bash
python3 scripts/ffmpeg_recipe.py --task scale --input in.mp4 --output out.mp4 --width 1080
```
```bash
python3 scripts/ffmpeg_recipe.py --task web --input in.mp4 --output out.mp4
```
```bash
python3 scripts/ffmpeg_recipe.py --task subtitles --input in.mp4 --srt subs.srt --output out.mp4
```

Runs fully offline, Python 3.12 standard library only, no API keys, no network.

## Contents

- `SKILL.md` — skill description and use cases;
- `SKILL.en.md` — English version;
- `scripts/ffmpeg_recipe.py` — working script;
- `examples/demo.md` — example input and output;
- `server.json` — MCP manifest.

## Exit codes

0 — success; 1 — input error; 2 — problems found.

## License

MIT, see `LICENSE`.
