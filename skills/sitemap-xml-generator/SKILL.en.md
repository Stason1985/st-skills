---
name: sitemap-xml-generator
description: Builds sitemap.xml from a folder of HTML pages: reads title and meta description, sets priority and change frequency by path depth, and writes valid XML. Checks empty titles, duplicate URLs and broken internal links. Use before publishing a site. Works offline.
license: MIT
---

# Sitemap Gen — sitemap builder

## When to use

- собрать sitemap.xml для сайта;
- найти битые внутренние ссылки;
- проверить заголовки страниц;

## Usage

```bash
python3 scripts/sitemap_gen.py --root ./site --base https://example.ru --out sitemap.xml
```
```bash
python3 scripts/sitemap_gen.py --root ./site --base https://example.ru --json
```
```bash
python3 scripts/sitemap_gen.py --demo
```

## What it does

- Обходит папку рекурсивно и собирает все .html-страницы
- Читает <title> и meta description каждой страницы
- Проставляет <changefreq> и <priority> по глубине пути
- Ищет дубли URL, пустые title и отсутствие description
- Проверяет внутренние ссылки на несуществующие файлы

## Exit codes

0 — проверки пройдены; 2 — найдены замечания; 1 — ошибка ввода

## Limitations

- Только стандартная библиотека Python 3.12
- Работает офлайн, без сети и API-ключей
- Работает с локальными HTML-файлами, без обращения к сайту
