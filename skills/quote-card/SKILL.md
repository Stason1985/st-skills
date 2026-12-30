---
name: quote-card
description: "-h, --help show this help message and exit. Применяй, когда готовит разметку карточки с цитатой: перенос строк под заданную ширину, подбор кегля, контрастная палитра и служебный JSON для рендера. Keywords: карточка цитаты, quote card, цитата."
license: MIT
---

# Quote Card — карточка цитаты

## Когда применять

- готовит разметку карточки с цитатой: перенос строк под заданную ширину, подбор кегля, контрастная палитра и служебный JSON для рендера.

## Как использовать

```bash
python3 scripts/quote_card.py --text quote.txt --width 40 --font-size 48
```
```bash
python3 scripts/quote_card.py --text quote.txt --palette yellow --json --out card.json
```
```bash
python3 scripts/quote_card.py --demo
```

## Что делает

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

## Код выхода

0 — успех; 1 — ошибка ввода (файл не найден или неверные параметры); 2 — нарушения или переполнение, если навык их проверяет.

## Ограничения

- Только стандартная библиотека Python 3.12
- Работает офлайн, без сети и API-ключей
- Текстовый анализ — статистический, без вызова языковой модели

## Пример данных

См. `examples/demo.md`.
