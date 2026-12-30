---
name: readability
description: "-h, --help show this help message and exit. Keywords: читаемость, сложность текста, читабельность."
license: MIT
---

# Readability — читаемость

## Когда применять

- считает метрики читаемости русского текста: слова, предложения, сложные слова, средняя длина предложения и слогов, индекс в трудности и список сложных мест.

## Как использовать

```bash
python3 scripts/readability.py --text article.md
```
```bash
python3 scripts/readability.py --text article.md --max-score 60 --json
```
```bash
python3 scripts/readability.py --demo
```

## Что делает

- `-h, --help            show this help message and exit`
- `--text TEXT           файл с текстом`
- `--max-score MAX_SCORE`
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
