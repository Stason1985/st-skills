# Plain Translate — простым языком

Переписывает текст простым языком: заменяет сложные слова на понятные, делит длинные предложения, убирает канцелярские обороты.

## Возможности

- `-h, --help            show this help message and exit`
- `--text TEXT           файл с исходным текстом`
- `--level {1,2,3}       глубина упрощения (1-3)`
- `--max-sentence MAX_SENTENCE`
- `--out OUT             файл для упрощённого текста`
- `--json`
- `--demo`
- `--self-test`

## Установка

```bash
npm install -g @szhmi/plain-translate-spru
plain-translate-spru --help
```

Подробности — в `INSTALL.md`.

## Использование

```bash
python3 scripts/plain_translate.py --text doc.md
```
```bash
python3 scripts/plain_translate.py --text doc.md --level 3 --max-sentence 15 --out simple.md
```
```bash
python3 scripts/plain_translate.py --demo
```

Навык работает офлайн, только стандартная библиотека Python 3.12, без API-ключей и сети.

## Состав

- `SKILL.md` — описание навыка и сценарии применения;
- `SKILL.en.md` — английская версия;
- `scripts/plain_translate.py` — рабочий скрипт;
- `examples/demo.md` — пример входа и выхода;
- `server.json` — манифест MCP.

## Лицензия

MIT, см. [LICENSE](LICENSE).
