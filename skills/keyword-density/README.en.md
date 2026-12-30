# Плотность ключевых слов — keyword-density

S.T. skill from the "Сайт и SEO" block (web).

Считает плотность ключевых слов и фраз в тексте: частотность, число употреблений, переспам и разброс по тексту.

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

- подсчёт вхождений ключей и фраз
- плотность в процентах от слов и от символов
- норма слова по алгоритму частотности (стоп-слова)
- поиск переспама по порогу
- равномерность распределения по абзацам

## Install

```bash
cp -r keyword-density ~/.agents/skills/
python3 keyword-density/scripts/keyword_density.py --self-test
```

## Examples

```bash
python3 scripts/keyword_density.py --text page.md --keywords 'новостройка,ЖК'
python3 scripts/keyword_density.py --text page.md --keywords 'новостройка' --json --limit 3
```

## License

MIT