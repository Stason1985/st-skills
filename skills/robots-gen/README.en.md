# Генератор robots.txt — robots-gen

S.T. skill from the "Сайт и SEO" block (web).

Генерирует robots.txt с правилами Allow/Disallow, запретом служебных путей и ссылкой на sitemap, а также проверяет существующий файл.

## Features

- генерация robots.txt из набора правил
- шаблоны закрытия служебных путей и лид-страниц
- проверка существующего robots.txt: правила, sitemap, лишние пробелы
- разбор правил в структурированный вид

## Install

```bash
cp -r robots-gen ~/.agents/skills/
python3 robots-gen/scripts/robots_gen.py --self-test
```

## Examples

```bash
python3 scripts/robots_gen.py --out robots.txt --sitemap https://example.com/sitemap.xml
python3 scripts/robots_gen.py --check robots.txt
```

## License

MIT
