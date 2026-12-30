# Glossary — terms glossary

Builds a glossary from a text: finds abbreviations and given terms, counts occurrences case-insensitively, looks for nearby definitions and prints a table with term, expansion and frequency. Use to decode abbreviations in a contract, spec or guide. Works offline.

## Free, forever

The Free tier is open to everyone, forever — no key, no card. A star and a review are
not a paywall, they are a bonus on top:

| Action | What you get | How it is verified |
|---|---|---|
| ⭐ GitHub star | +1 month of Pro (all skills and recipes) | automatically, in 2 seconds |
| 📝 Catalogue review or a case post | Lifetime at 50 % off — a 9 950 ₽ promo code | manually: link or screenshot |
| 🐛 Case study or bug report | Pro forever | manually: an issue or a public case |

Claim a bonus: https://st-skills.ru/reward/
Repository: https://github.com/Stason1985/st-skills

## Features

- Находит аббревиатуры вида «ДДУ» и термины из списка пользователя
- Считает частоту без учёта регистра
- Ищет определения рядом: «Термин: определение» и в скобках
- Отсеивает термины с частотой ниже --min-count
- Выводит Markdown-таблицу или JSON

## Install

Copy the skill folder and run the script:

```bash
python3 scripts/glossary.py --demo
```

See `INSTALL.md` for details.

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

## Exit codes

0 — успех; 2 — термины не найдены; 1 — ошибка ввода

## License

MIT. See `LICENSE`.