# Плотность ключевых слов — keyword-density

Навык S.T. из блока «Сайт и SEO» (web).

Считает плотность ключевых слов и фраз в тексте: частотность, число употреблений, переспам и разброс по тексту.

## Возможности

- подсчёт вхождений ключей и фраз
- плотность в процентах от слов и от символов
- норма слова по алгоритму частотности (стоп-слова)
- поиск переспама по порогу
- равномерность распределения по абзацам

## Установка

```bash
cp -r keyword-density ~/.agents/skills/
python3 keyword-density/scripts/keyword_density.py --self-test
```

## Примеры

```bash
python3 scripts/keyword_density.py --text page.md --keywords 'новостройка,ЖК'
python3 scripts/keyword_density.py --text page.md --keywords 'новостройка' --json --limit 3
```

## Документы

- `SKILL.md` — описание навыка для агента
- `scripts/keyword_density.py` — рабочий скрипт (Python 3.12, только стандартная библиотека)
- `examples/demo.md` — пример входа и выхода
- `INSTALL.md` — установка и запуск

## Лицензия

MIT
