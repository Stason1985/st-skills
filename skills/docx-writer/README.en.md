# DOCX Writer — document builder

Builds a DOCX from Markdown-like text: headings, paragraphs, lists, quotes and code blocks become document styles. Works through zipfile and XML, without external libraries. Prints the structure before building. Use to hand a client a document. Works offline.

## Features

- Распознаёт заголовки, абзацы, маркированные списки, цитаты и блоки кода
- Собирает валидный .docx через zipfile и XML без сторонних библиотек
- Печатает структуру документа и выходит, не создавая файл
- Задаёт заголовок документа отдельным параметром
- Проверяет, что результат открывается как zip-архив с нужными частями

## Install

Copy the skill folder and run the script:

```bash
python3 scripts/docx_writer.py --demo
```

See `INSTALL.md` for details.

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

## Exit codes

0 — успех; 2 — документ собран, но есть замечания к структуре; 1 — ошибка ввода

## License

MIT. See `LICENSE`.
