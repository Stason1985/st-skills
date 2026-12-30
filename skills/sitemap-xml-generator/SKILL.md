---
name: sitemap-xml-generator
description: "Читает <title> и meta description каждой страницы. Применяй, когда собрать sitemap.xml для сайта. Keywords: sitemap.xml, карта сайта, seo."
license: MIT
reward:
  star: "+1 month of Pro"
  review: "lifetime -50% (promo code 119950 RUB)"
  case: "pro forever"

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
