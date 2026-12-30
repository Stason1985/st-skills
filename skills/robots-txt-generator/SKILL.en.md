---
name: robots-txt-generator
description: Генерирует robots.txt с правилами Allow/Disallow, запретом служебных путей и ссылкой на sitemap, а также проверяет существующий файл. Use it for tasks from the "Сайт и SEO" block.
license: MIT
---

# Генератор robots.txt (robots-txt-generator)

## When to use

- нужно настроить robots.txt для нового сайта или лендинга
- проверить, что служебные и лид-страницы закрыты от индексации
- robots.txt есть, но непонятно, что он закрывает

## How to use

```bash
python3 scripts/robots_gen.py --out robots.txt --sitemap https://example.com/sitemap.xml
```

```bash
python3 scripts/robots_gen.py --check robots.txt
```

```bash
python3 scripts/robots_gen.py --self-test
```

## What it does

| Feature | Status |
|---|---|
| генерация robots.txt из набора правил | implemented |
| шаблоны закрытия служебных путей и лид-страниц | implemented |
| проверка существующего robots.txt: правила, sitemap, лишние пробелы | implemented |
| разбор правил в структурированный вид | implemented |

## Exit codes

| Code | Meaning |
|---|---|
| 0 | success |
| 1 | bad input or missing file |
| 2 | problems found |

## Limits

- не ходит в сеть и не проверяет HTTP-статусы страниц
- поддерживается базовый синтаксис User-agent, Allow, Disallow, Sitemap
- wildcard-правила разбираются в упрощённом виде

Portfolio block: web — Сайт и SEO.
