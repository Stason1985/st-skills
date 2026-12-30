# Fact Check Lite — fact checking

Checks a text for unsupported claims: numbers without units, absolute wording, facts that do not match a local source. Returns a list of findings with type and fragment. Use before publishing a text, post or commercial proposal. Works offline.

## Features

- Извлекает факты с числами и единицами измерения, распознаёт сокращения млн, тыс, %
- Ищет абсолютные формулировки: «гарантированно», «лучший», «самый», «100 %»
- Сравнивает значения фактов с числами из локального файла-источника
- Помечает числа без единицы и ссылки без указания источника
- Выводит отчёт в Markdown или JSON, код выхода 2 при найденных замечаниях

## Install

Copy the skill folder and run the script:

```bash
python3 scripts/fact_check_lite.py --demo
```

See `INSTALL.md` for details.

## Usage

```bash
python3 scripts/fact_check_lite.py --text article.txt --sources source.txt
```
```bash
python3 scripts/fact_check_lite.py --text article.txt --out report.md
```
```bash
python3 scripts/fact_check_lite.py --demo
```

## Exit codes

0 — замечаний нет; 2 — найдены замечания; 1 — ошибка ввода

## License

MIT. See `LICENSE`.
