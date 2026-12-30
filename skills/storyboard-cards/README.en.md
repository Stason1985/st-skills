# Карточки раскадровки — storyboard-cards

S.T. skill from the "Видео и виал" block (video).

Разбирает сценарий на карточки раскадровки: тайминг, текст на экране, тип кадра, длительность и общий хронометраж ролика.

## Features

- разбор сценария на блоки по маркерам или абзацам
- автоматический тайминг по числу слов
- типы кадров: текст, интерьер, 3D-бокс, CTA
- общий хронометраж и проверка лимита длины
- выгрузка в Markdown и JSON

## Install

```bash
cp -r storyboard-cards ~/.agents/skills/
python3 storyboard-cards/scripts/storyboard_cards.py --self-test
```

## Examples

```bash
python3 scripts/storyboard_cards.py --script scenario.md --out cards.md
python3 scripts/storyboard_cards.py --script scenario.md --limit 30 --json
```

## License

MIT
