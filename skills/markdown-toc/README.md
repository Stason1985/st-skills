# Оглавление Markdown — markdown-toc

Навык S.T. из блока «Операционка» (ops).

Строит оглавление для Markdown-файла или папки документов: заголовки, якоря, уровни вложенности, вставка между маркерами.

## Возможности

- сбор заголовков и генерация ссылок-якорей
- вставка оглавления между маркерами <!-- toc -->/<!-- /toc --> или в начало файла
- построение оглавления по папке с относительными ссылками
- проверка существующих якорей и битых ссылок внутри документа

## Установка

```bash
cp -r markdown-toc ~/.agents/skills/
python3 markdown-toc/scripts/markdown_toc.py --self-test
```

## Примеры

```bash
python3 scripts/markdown_toc.py --file doc.md --insert
python3 scripts/markdown_toc.py --dir docs/ --out toc.md
```

## Документы

- `SKILL.md` — описание навыка для агента
- `scripts/markdown_toc.py` — рабочий скрипт (Python 3.12, только стандартная библиотека)
- `examples/demo.md` — пример входа и выхода
- `INSTALL.md` — установка и запуск

## Лицензия

MIT
