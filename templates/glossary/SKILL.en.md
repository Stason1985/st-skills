---
name: glossary
description: Builds a glossary from a text: finds abbreviations and given terms, counts occurrences case-insensitively, looks for nearby definitions and prints a table with term, expansion and frequency. Use to decode abbreviations in a contract, spec or guide. Works offline.
license: MIT
---

# Glossary — terms glossary

## When to use

- расшифровать сокращения в документе;
- собрать словарь терминов по тексту;
- найти термины без определений;

## Usage

```bash
python3 scripts/glossary.py --text contract.txt --terms terms.txt --min-count 2
```
```bash
python3 scripts/glossary.py --text contract.txt --out glossary.md
```
```bash
python3 scripts/glossary.py --demo
```

## What it does

- Находит аббревиатуры вида «ДДУ» и термины из списка пользователя
- Считает частоту без учёта регистра
- Ищет определения рядом: «Термин: определение» и в скобках
- Отсеивает термины с частотой ниже --min-count
- Выводит Markdown-таблицу или JSON

## Exit codes

0 — успех; 2 — термины не найдены; 1 — ошибка ввода

## Limitations

- Только стандартная библиотека Python 3.12
- Работает офлайн, без сети и API-ключей
- Расшифровки берутся из самого текста, а не из внешних словарей
