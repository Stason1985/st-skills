# Plain Translate — простым языком

Переписывает текст простым языком: заменяет сложные слова на понятные, делит длинные предложения, убирает канцелярские обороты.

## Бесплатно и навсегда

Free-тариф открыт всем и навсегда — без ключа и без карты. Звезда и отзыв — не пропуск,
а бонус сверху:

| Действие | Что даём | Как проверить |
|---|---|---|
| ⭐ Звезда на GitHub | +1 месяц Pro (все навыки и рецепты) | автоматически, за 2 секунды |
| 📝 Отзыв в каталоге или кейс-пост | Lifetime со скидкой 50 % — промокод на 9 950 ₽ | вручную: ссылка или скриншот |
| 🐛 Кейс или баг-репорт | Pro навсегда | вручную: тикет или публичный кейс |

Получить бонус: https://st-skills.ru/reward/
Репозиторий: https://github.com/Stason1985/st-skills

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