# Thumbnail Plan — cover and shot plan

Builds a cover and shot plan for a vertical reel: three cover options with headline, subline and rationale, 1080x1920 canvas and safe-area requirements, and a shot table with timing. Checks text length, overlapping shots, a hook in the first shot and a call to action in the last one. Use before rendering. Works offline.

## Features

- Три варианта обложки: цена или площадь, название объекта, заголовок ролика
- Требования к холсту 1080x1920, 30 fps и безопасным зонам
- Таблица кадров с таймингом и текстом
- Проверки: длина текста, пересечение кадров, выход за длительность
- Проверяет наличие хука в первом кадре и призыва в последнем

## Install

Copy the skill folder and run the script:

```bash
python3 scripts/thumbnail_plan.py --demo
```

See `INSTALL.md` for details.

## Usage

```bash
python3 scripts/thumbnail_plan.py --file reel.json
```
```bash
python3 scripts/thumbnail_plan.py --file reel.json --out plan.md
```
```bash
python3 scripts/thumbnail_plan.py --demo
```

## Exit codes

0 — план без замечаний; 2 — есть замечания к плану; 1 — ошибка ввода

## License

MIT. See `LICENSE`.
