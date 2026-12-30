---
name: sitemap-gen
description: Строит sitemap.xml по папке с HTML-страницами: читает title и meta description, проставляет приоритет и частоту обновления по глубине пути, пишет готовый XML. Проверяет пустые заголовки, дубли URL и битые внутренние ссылки. Используй перед публикацией сайта. Работает офлайн.
license: MIT
---

# Sitemap Gen — карта сайта

## Когда применять

- собрать sitemap.xml для сайта
- найти битые внутренние ссылки
- проверить заголовки страниц

## Как использовать

```bash
python3 scripts/sitemap_gen.py --root ./site --base https://example.ru --out sitemap.xml
```
```bash
python3 scripts/sitemap_gen.py --root ./site --base https://example.ru --json
```
```bash
python3 scripts/sitemap_gen.py --demo
```

## Что делает

- Обходит папку рекурсивно и собирает все .html-страницы
- Читает <title> и meta description каждой страницы
- Проставляет <changefreq> и <priority> по глубине пути
- Ищет дубли URL, пустые title и отсутствие description
- Проверяет внутренние ссылки на несуществующие файлы

## Код выхода

0 — проверки пройдены; 2 — найдены замечания; 1 — ошибка ввода

## Ограничения

- Только стандартная библиотека Python 3.12
- Работает офлайн, без сети и API-ключей
- Работает с локальными HTML-файлами, без обращения к сайту

## Пример данных

См. `examples/demo.md`.
