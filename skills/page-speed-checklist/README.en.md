# Page Speed Checklist — page speed checklist

Checks a finished HTML page against a speed checklist: HTML size, image and script counts, lazy loading, image alt text, width and height attributes, meta description, viewport, web fonts and inline styles. Produces a table with a verdict per item. Use before publishing a landing page. Works offline.

## Features

- Проверяет размер HTML и количество ресурсов на странице
- Ищет картинки без loading=lazy, без alt и без width/height
- Проверяет наличие meta description и viewport
- Считает скрипты, CSS-файлы, веб-шрифты и инлайн-стили
- Разделяет критичные замечания и предупреждения, код выхода 2 при критичных

## Install

Copy the skill folder and run the script:

```bash
python3 scripts/page_speed_checklist.py --demo
```

See `INSTALL.md` for details.

## Usage

```bash
python3 scripts/page_speed_checklist.py --file page.html
```
```bash
python3 scripts/page_speed_checklist.py --file page.html --out checklist.md
```
```bash
python3 scripts/page_speed_checklist.py --demo
```

## Exit codes

0 — критичных замечаний нет; 2 — есть критичные замечания; 1 — ошибка ввода

## License

MIT. See `LICENSE`.
