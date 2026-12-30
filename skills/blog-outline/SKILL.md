---
name: blog-outline
description: "-h, --help show this help message and exit. Применяй, когда собирает структуру статьи: заголовки, подпункты и распределение слов по блокам на основе темы и ключевых слов. Keywords: структура статьи, оглавление, seo, план текста."
license: MIT
---

# Blog Outline — каркас статьи

## Когда применять

- собирает структуру статьи: заголовки, подпункты и распределение слов по блокам на основе темы и ключевых слов.

## Как использовать

```bash
python3 scripts/blog_outline.py --topic «Новостройки» --keywords новостройки,ипотека
```
```bash
python3 scripts/blog_outline.py --topic «ЖК» --sections 5 --json
```
```bash
python3 scripts/blog_outline.py --demo
```

## Что делает

- `-h, --help            show this help message and exit`
- `--topic TOPIC         тема статьи`
- `--keywords KEYWORDS   ключевые слова через запятую`
- `--sections SECTIONS   число разделов (3-7)`
- `--total-words TOTAL_WORDS`
- `--input INPUT         JSON-файл с полями topic, keywords, sections,`
- `--out OUT             файл для сохранения плана (md)`
- `--json                вывести JSON`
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
