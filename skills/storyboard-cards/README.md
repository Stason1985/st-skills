# Карточки раскадровки — storyboard-cards

Навык S.T. из блока «Видео и виал» (video).

Разбирает сценарий на карточки раскадровки: тайминг, текст на экране, тип кадра, длительность и общий хронометраж ролика.

## Возможности

- разбор сценария на блоки по маркерам или абзацам
- автоматический тайминг по числу слов
- типы кадров: текст, интерьер, 3D-бокс, CTA
- общий хронометраж и проверка лимита длины
- выгрузка в Markdown и JSON

## Установка

```bash
cp -r storyboard-cards ~/.agents/skills/
python3 storyboard-cards/scripts/storyboard_cards.py --self-test
```

## Примеры

```bash
python3 scripts/storyboard_cards.py --script scenario.md --out cards.md
python3 scripts/storyboard_cards.py --script scenario.md --limit 30 --json
```

## Документы

- `SKILL.md` — описание навыка для агента
- `scripts/storyboard_cards.py` — рабочий скрипт (Python 3.12, только стандартная библиотека)
- `examples/demo.md` — пример входа и выхода
- `INSTALL.md` — установка и запуск

## Лицензия

MIT
