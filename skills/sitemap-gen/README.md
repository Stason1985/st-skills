# Sitemap Gen — карта сайта

Строит sitemap.xml по папке с HTML-страницами: читает title и meta description, проставляет приоритет и частоту обновления по глубине пути, пишет готовый XML. Проверяет пустые заголовки, дубли URL и битые внутренние ссылки. Используй перед публикацией сайта. Работает офлайн.

## Возможности

- Обходит папку рекурсивно и собирает все .html-страницы
- Читает <title> и meta description каждой страницы
- Проставляет <changefreq> и <priority> по глубине пути
- Ищет дубли URL, пустые title и отсутствие description
- Проверяет внутренние ссылки на несуществующие файлы

## Установка

Скопируйте папку навыка и запустите скрипт:

```bash
python3 scripts/sitemap_gen.py --demo
```

Подробности — в `INSTALL.md`.

## Использование

```bash
python3 scripts/sitemap_gen.py --root ./site --base https://example.ru --out sitemap.xml
```
```bash
python3 scripts/sitemap_gen.py --root ./site --base https://example.ru --json
```
```bash
python3 scripts/sitemap_gen.py --demo
```

## Код выхода

0 — проверки пройдены; 2 — найдены замечания; 1 — ошибка ввода

## Лицензия

MIT. Файл `LICENSE`.
