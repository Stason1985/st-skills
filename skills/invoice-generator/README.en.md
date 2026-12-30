# Генератор счёта — invoice-generator

S.T. skill from the "Документы и отчёты" block (docs).

Формирует счёт и КП по позициям: нумерация строк, суммы, НДС, итог, реквизиты — в Markdown, HTML и JSON.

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

- счёт из JSON-позиций: количество, цена, скидка, НДС
- проверка арифметики по каждой строке и по итогу
- экспорт в Markdown, HTML и JSON
- нумерация позиций и итоговые строки
- шаблон реквизитов клиента и исполнителя

## Install

```bash
cp -r invoice-generator ~/.agents/skills/
python3 invoice-generator/scripts/invoice_gen.py --self-test
```

## Examples

```bash
python3 scripts/invoice_gen.py --input items.json --out invoice.md
python3 scripts/invoice_gen.py --input items.json --html invoice.html --json invoice.json
```

## License

MIT