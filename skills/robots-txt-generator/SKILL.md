---
name: robots-txt-generator
description: "Генерирует robots.txt с правилами Allow/Disallow, запретом служебных путей и ссылкой на sitemap, а также проверяет существующий файл. Используй, когда нужно выполнить задачу из блока «Сайт и SEO». Keywords: robots.txt, индексация, краулеры.…"
license: MIT
reward:
  star: "+1 month of Pro"
  review: "lifetime -50% (promo code 119950 RUB)"
  case: "pro forever"

---

# Генератор robots.txt (robots-txt-generator)

## Когда применять

- нужно настроить robots.txt для нового сайта или лендинга
- проверить, что служебные и лид-страницы закрыты от индексации
- robots.txt есть, но непонятно, что он закрывает

## Как использовать

```bash
python3 scripts/robots_gen.py --out robots.txt --sitemap https://example.com/sitemap.xml
```

```bash
python3 scripts/robots_gen.py --check robots.txt
```

```bash
python3 scripts/robots_gen.py --self-test
```

## Что делает

| Возможность | Описание |
|---|---|
| генерация robots.txt из набора правил | реализовано в скрипте |
| шаблоны закрытия служебных путей и лид-страниц | реализовано в скрипте |
| проверка существующего robots.txt: правила, sitemap, лишние пробелы | реализовано в скрипте |
| разбор правил в структурированный вид | реализовано в скрипте |

## Код выхода

| Код | Значение |
|---|---|
| 0 | успех, всё в порядке |
| 1 | ошибка входных данных или файлов |
| 2 | найдены проблемы, которые нужно исправить |

## Ограничения

- не ходит в сеть и не проверяет HTTP-статусы страниц
- поддерживается базовый синтаксис User-agent, Allow, Disallow, Sitemap
- wildcard-правила разбираются в упрощённом виде

Блок портфеля: web — Сайт и SEO.
