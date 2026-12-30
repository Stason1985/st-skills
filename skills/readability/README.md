# Readability — читаемость

Считает метрики читаемости русского текста: слова, предложения, сложные слова, средняя длина предложения и слогов, индекс в трудности и список сложных мест.

## Возможности

- `-h, --help            show this help message and exit`
- `--text TEXT           файл с текстом`
- `--max-score MAX_SCORE`
- `--json`
- `--demo`
- `--self-test`

## Установка

```bash
npm install -g @szhmi/readability-spru
readability-spru --help
```

Подробности — в `INSTALL.md`.

## Использование

```bash
python3 scripts/readability.py --text article.md
```
```bash
python3 scripts/readability.py --text article.md --max-score 60 --json
```
```bash
python3 scripts/readability.py --demo
```

Навык работает офлайн, только стандартная библиотека Python 3.12, без API-ключей и сети.

## Состав

- `SKILL.md` — описание навыка и сценарии применения;
- `SKILL.en.md` — английская версия;
- `scripts/readability.py` — рабочий скрипт;
- `examples/demo.md` — пример входа и выхода;
- `server.json` — манифест MCP.

## Лицензия

MIT, см. [LICENSE](LICENSE).
