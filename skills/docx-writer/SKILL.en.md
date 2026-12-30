---
name: docx-writer
description: Builds a DOCX from Markdown-like text: headings, paragraphs, lists, quotes and code blocks become document styles. Works through zipfile and XML, without external libraries. Prints the structure before building. Use to hand a client a document. Works offline.
license: MIT
---

# DOCX Writer — document builder

## When to use

- собрать DOCX из готового текста;
- проверить структуру документа перед сборкой;
- оформить КП или отчёт в Word;

## Usage

```bash
python3 scripts/docx_writer.py --input doc.txt --output doc.docx
```
```bash
python3 scripts/docx_writer.py --input doc.txt --print-structure
```
```bash
python3 scripts/docx_writer.py --demo
```

## What it does

- Распознаёт заголовки, абзацы, маркированные списки, цитаты и блоки кода
- Собирает валидный .docx через zipfile и XML без сторонних библиотек
- Печатает структуру документа и выходит, не создавая файл
- Задаёт заголовок документа отдельным параметром
- Проверяет, что результат открывается как zip-архив с нужными частями

## Exit codes

0 — успех; 2 — документ собран, но есть замечания к структуре; 1 — ошибка ввода

## Limitations

- Только стандартная библиотека Python 3.12
- Работает офлайн, без сети и API-ключей
- Оформление базовое: без таблиц, картинок и колонтитулов
