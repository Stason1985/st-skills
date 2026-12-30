# Редактор тона — tone-editor

S.T. skill from the "Контент и текст" block (content).

Проверяет и правит тон текста: убирает канцелярит, штампы и эвфемизмы, подсвечивает пассивные формулировки и слишком сложные предложения.

## Features

- поиск канцеляризмов и штампов с подсказкой замены
- поиск эвфемизмов и размытых формулировок
- деление текста на предложения и оценка длины
- поиск пассивных конструкций («было сделано»)
- автоматическая замена по словарю замен
- итоговый отчёт: сколько правок, доля разговорных слов, средняя длина предложения

## Install

```bash
cp -r tone-editor ~/.agents/skills/
python3 tone-editor/scripts/tone_editor.py --self-test
```

## Examples

```bash
python3 scripts/tone_editor.py --text post.md --rules rules.json --out fixed.md
python3 scripts/tone_editor.py --text post.md --json
```

## License

MIT
