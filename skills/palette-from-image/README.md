# Палитра из картинки

Извлекает палитру из PNG-файла: основные цвета, их доли и текстовые варианты, JSON-выгрузка.

## Возможности

- собственный декодер PNG (чанки IHDR/IDAT, zlib, фильтры) без внешних библиотек
- квантование цветов и выборка характерных оттенков
- доля каждого цвета в кадре
- вывод в JSON и запись в файл

## Установка

```bash
npm install -g @szhmi/palette-from-image-spru
palette-from-image-spru --help
```

Подробности — в [INSTALL.md](INSTALL.md).

## Использование

```bash
python3 scripts/palette_from_image.py --input photo.png --colors 6
```
```bash
python3 scripts/palette_from_image.py --input photo.png --colors 4 --json
```
```bash
python3 scripts/palette_from_image.py --input photo.png --colors 6 --out palette.json
```

Навык работает офлайн, только стандартная библиотека Python 3.12, без API-ключей и сети.

## Состав

- `SKILL.md` — описание навыка и сценарии применения;
- `SKILL.en.md` — английская версия;
- `scripts/palette_from_image.py` — рабочий скрипт;
- `examples/demo.md` — пример входа и выхода;
- `server.json` — манифест MCP.

## Код выхода

0 — успех; 1 — ошибка ввода; 2 — найдены проблемы.

## Лицензия

MIT, файл `LICENSE`.
