# Генератор robots.txt — robots-gen

Навык S.T. из блока «Сайт и SEO» (web).

Генерирует robots.txt с правилами Allow/Disallow, запретом служебных путей и ссылкой на sitemap, а также проверяет существующий файл.

## Возможности

- генерация robots.txt из набора правил
- шаблоны закрытия служебных путей и лид-страниц
- проверка существующего robots.txt: правила, sitemap, лишние пробелы
- разбор правил в структурированный вид

## Установка

```bash
cp -r robots-gen ~/.agents/skills/
python3 robots-gen/scripts/robots_gen.py --self-test
```

## Примеры

```bash
python3 scripts/robots_gen.py --out robots.txt --sitemap https://example.com/sitemap.xml
python3 scripts/robots_gen.py --check robots.txt
```

## Документы

- `SKILL.md` — описание навыка для агента
- `scripts/robots_gen.py` — рабочий скрипт (Python 3.12, только стандартная библиотека)
- `examples/demo.md` — пример входа и выхода
- `INSTALL.md` — установка и запуск

## Лицензия

MIT
