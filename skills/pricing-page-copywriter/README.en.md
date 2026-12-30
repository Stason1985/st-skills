# Тексты о цене — pricing-page-copywriter

S.T. skill from the "Лиды и продажи" block (lead).

Готовит варианты текстов о стоимости под канал (пост, лендинг, скрипт, КП) с оговорками, якорем цены и призывом к действию.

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

- генерация вариантов под каналы: пост, лендинг, скрипт, КП
- структура: ценность, якорь, включено в цену, оговорка, CTA
- проверка длины под лимиты канала
- подстановка цены и пересчёт цены за единицу
- выгрузка всех вариантов в Markdown или JSON

## Install

```bash
cp -r pricing-page-copywriter ~/.agents/skills/
python3 pricing-page-copywriter/scripts/pricing_copy.py --self-test
```

## Examples

```bash
python3 scripts/pricing_copy.py --price 189000 --unit 'за м²' --out price.md
python3 scripts/pricing_copy.py --price 189000 --unit 'за м²' --json
```

## License

MIT