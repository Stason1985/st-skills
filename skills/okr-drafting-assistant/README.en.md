# Черновик OKR — okr-drafting-assistant

S.T. skill from the "Операционка" block (ops).

Собирает черновик OKR из целей и ключевых результатов, оценивает измеримость формулировок, считает средний уровень уверенности и делает сводку.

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

- структура: цель, ключевые результаты, метрика, значение, уверенность
- проверка измеримости: есть ли метрика, число, срок
- поиск размытых глаголов без числа
- средний уровень уверенности по цели и по периоду
- экспорт в Markdown и JSON

## Install

```bash
cp -r okr-drafting-assistant ~/.agents/skills/
python3 okr-drafting-assistant/scripts/okr_draft.py --self-test
```

## Examples

```bash
python3 scripts/okr_draft.py --input okr.json --out okr.md
python3 scripts/okr_draft.py --input okr.json --json
```

## License

MIT