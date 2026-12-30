---
name: keyword-density
description: Считает плотность ключевых слов и фраз в тексте: частотность, число употреблений, переспам и разброс по тексту. Use it for tasks from the "Сайт и SEO" block.
license: MIT
---

# Плотность ключевых слов (keyword-density)

## When to use

- нужно проверить SEO-текст на переспам ключевыми словами
- считать плотность фраз из нескольких слов
- найти места, где ключ сбивается в кучу

## How to use

```bash
python3 scripts/keyword_density.py --text page.md --keywords 'новостройка,ЖК'
```

```bash
python3 scripts/keyword_density.py --text page.md --keywords 'новостройка' --json --limit 3
```

```bash
python3 scripts/keyword_density.py --self-test
```

## What it does

| Feature | Status |
|---|---|
| подсчёт вхождений ключей и фраз | implemented |
| плотность в процентах от слов и от символов | implemented |
| норма слова по алгоритму частотности (стоп-слова) | implemented |
| поиск переспама по порогу | implemented |
| равномерность распределения по абзацам | implemented |

## Exit codes

| Code | Meaning |
|---|---|
| 0 | success |
| 1 | bad input or missing file |
| 2 | problems found |

## Limits

- нет учёта словоформ: «квартира» и «квартиру» считаются разными словами
- пороги плотности — настраиваемые, не «правильные» значения поисковика
- не учитывает мета-теги и заголовки отдельно

Portfolio block: web — Сайт и SEO.
