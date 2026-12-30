---
name: plain-translate
description: "-h, --help show this help message and exit. Применяй, когда переписывает текст простым языком: заменяет сложные слова на понятные, делит длинные предложения, убирает канцелярские обороты. Keywords: простой перевод, перевод текста, english."
license: MIT
---

# Plain Translate — простым языком

## Когда применять

- переписывает текст простым языком: заменяет сложные слова на понятные, делит длинные предложения, убирает канцелярские обороты.

## Как использовать

```bash
python3 scripts/plain_translate.py --text doc.md
```
```bash
python3 scripts/plain_translate.py --text doc.md --level 3 --max-sentence 15 --out simple.md
```
```bash
python3 scripts/plain_translate.py --demo
```

## Что делает

- `-h, --help            show this help message and exit`
- `--text TEXT           файл с исходным текстом`
- `--level {1,2,3}       глубина упрощения (1-3)`
- `--max-sentence MAX_SENTENCE`
- `--out OUT             файл для упрощённого текста`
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
