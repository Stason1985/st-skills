# Команды ffmpeg

Собирает готовые команды ffmpeg под типовые задачи: масштаб, обрезка, склейка, звук, обложка, водяной знак, субтитры, web-ролик и GIF.

## Возможности

- задачи: scale, crop, concat, audio, thumbnail, watermark, subtitles, web, gif, reels, trim
- экранирование путей и аргументов
- готовый JSON с командой и параметрами
- вывод команды в stdout или запись в файл

## Установка

```bash
npm install -g @szhmi/ffmpeg-recipe-spru
ffmpeg-recipe-spru --help
```

Подробности — в [INSTALL.md](INSTALL.md).

## Использование

```bash
python3 scripts/ffmpeg_recipe.py --task scale --input in.mp4 --output out.mp4 --width 1080
```
```bash
python3 scripts/ffmpeg_recipe.py --task web --input in.mp4 --output out.mp4
```
```bash
python3 scripts/ffmpeg_recipe.py --task subtitles --input in.mp4 --srt subs.srt --output out.mp4
```

Навык работает офлайн, только стандартная библиотека Python 3.12, без API-ключей и сети.

## Состав

- `SKILL.md` — описание навыка и сценарии применения;
- `SKILL.en.md` — английская версия;
- `scripts/ffmpeg_recipe.py` — рабочий скрипт;
- `examples/demo.md` — пример входа и выхода;
- `server.json` — манифест MCP.

## Код выхода

0 — успех; 1 — ошибка ввода; 2 — найдены проблемы.

## Лицензия

MIT, файл `LICENSE`.
