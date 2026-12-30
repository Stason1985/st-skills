# Генератор SVG-иконок

Генерирует простые SVG-иконки: circle, square, triangle, star, arrow, diamond, line, bolt — с заливкой, обводкой, скруглением и фоном.

## Возможности

- 8 базовых фигур
- размер иконки, viewBox, заливка, обводка и её толщина
- скругление углов и необязательный фон
- проверка результата парсером XML
- вывод в stdout или запись в файл

## Установка

```bash
npm install -g @szhmi/svg-icon-gen-spru
svg-icon-gen-spru --help
```

Подробности — в [INSTALL.md](INSTALL.md).

## Использование

```bash
python3 scripts/svg_icon_gen.py --shape circle --size 64 --out icon.svg
```
```bash
python3 scripts/svg_icon_gen.py --shape arrow --fill '#f5c518' --stroke '#111111'
```
```bash
python3 scripts/svg_icon_gen.py --list-shapes
```

Навык работает офлайн, только стандартная библиотека Python 3.12, без API-ключей и сети.

## Состав

- `SKILL.md` — описание навыка и сценарии применения;
- `SKILL.en.md` — английская версия;
- `scripts/svg_icon_gen.py` — рабочий скрипт;
- `examples/demo.md` — пример входа и выхода;
- `server.json` — манифест MCP.

## Код выхода

0 — успех; 1 — ошибка ввода; 2 — найдены проблемы.

## Лицензия

MIT, файл `LICENSE`.
