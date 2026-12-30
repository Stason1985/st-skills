# Плотность ключевых слов — keyword-density

S.T. skill from the "Сайт и SEO" block (web).

Считает плотность ключевых слов и фраз в тексте: частотность, число употреблений, переспам и разброс по тексту.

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
