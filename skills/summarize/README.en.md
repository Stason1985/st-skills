# Summarize — text summary

Summarises a long text: splits it into sentences, scores them by meaningful-word frequency and position, picks the main theses, builds a heading outline. Returns a Markdown summary with compression ratio. Use to condense a document, letter or article. Works offline.

## Features

- Делит текст на предложения и отсекает стоп-слова (в том числе английские)
- Считает частотность значимых слов и ранжирует предложения
- Учитывает позицию предложения: первые и последние строки весят больше
- Выбирает заданное число тезисов и сохраняет их порядок
- Собирает оглавление по заголовкам Markdown

## Install

Copy the skill folder and run the script:

```bash
python3 scripts/summarize.py --demo
```

See `INSTALL.md` for details.

## Usage

```bash
python3 scripts/summarize.py --text doc.txt --sentences 5
```
```bash
python3 scripts/summarize.py --text doc.txt --outline --out summary.md
```
```bash
python3 scripts/summarize.py --demo
```

## Exit codes

0 — успех; 2 — в тексте не нашлось подходящих предложений; 1 — ошибка ввода

## License

MIT. See `LICENSE`.
