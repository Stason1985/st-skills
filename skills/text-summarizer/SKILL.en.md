---
name: text-summarizer
description: Summarises a long text: splits it into sentences, scores them by meaningful-word frequency and position, picks the main theses, builds a heading outline. Returns a Markdown summary with compression ratio. Use to condense a document, letter or article. Works offline.
license: MIT
---

# Summarize — text summary

## When to use

- сжать длинный документ до тезисов;
- получить оглавление по заголовкам;
- подготовить краткое описание для поста;

## Usage

```bash
python3 scripts/text-summarizer.py --text doc.txt --sentences 5
```
```bash
python3 scripts/text-summarizer.py --text doc.txt --outline --out summary.md
```
```bash
python3 scripts/text-summarizer.py --demo
```

## What it does

- Делит текст на предложения и отсекает стоп-слова (в том числе английские)
- Считает частотность значимых слов и ранжирует предложения
- Учитывает позицию предложения: первые и последние строки весят больше
- Выбирает заданное число тезисов и сохраняет их порядок
- Собирает оглавление по заголовкам Markdown

## Exit codes

0 — успех; 2 — в тексте не нашлось подходящих предложений; 1 — ошибка ввода

## Limitations

- Только стандартная библиотека Python 3.12
- Работает офлайн, без сети и API-ключей
- Сжатие — статистическое, без вызова языковой модели
