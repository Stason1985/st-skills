# Оглавление Markdown — markdown-toc

S.T. skill from the "Операционка" block (ops).

Строит оглавление для Markdown-файла или папки документов: заголовки, якоря, уровни вложенности, вставка между маркерами.

## Features

- сбор заголовков и генерация ссылок-якорей
- вставка оглавления между маркерами <!-- toc -->/<!-- /toc --> или в начало файла
- построение оглавления по папке с относительными ссылками
- проверка существующих якорей и битых ссылок внутри документа

## Install

```bash
cp -r markdown-toc ~/.agents/skills/
python3 markdown-toc/scripts/markdown_toc.py --self-test
```

## Examples

```bash
python3 scripts/markdown_toc.py --file doc.md --insert
python3 scripts/markdown_toc.py --dir docs/ --out toc.md
```

## License

MIT
