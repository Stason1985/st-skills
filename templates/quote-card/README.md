# Quote Card — карточка цитаты

Готовит разметку карточки с цитатой: перенос строк под заданную ширину, подбор кегля, контрастная палитра и служебный JSON для рендера.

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
- `--text TEXT           файл с текстом цитаты`
- `--width WIDTH         ширина в символах`
- `--font-size FONT_SIZE`
- `--max-lines MAX_LINES`
- `--palette {light,dark,yellow}`
- `--author AUTHOR       подпись автора`
- `--out OUT             файл для JSON-макета`
- `--json`
- `--demo`
- `--self-test`

## Установка

```bash
npm install -g @szhmi/quote-card-spru
quote-card-spru --help
```

Подробности — в `INSTALL.md`.

## Использование

```bash
python3 scripts/quote_card.py --text quote.txt --width 40 --font-size 48
```
```bash
python3 scripts/quote_card.py --text quote.txt --palette yellow --json --out card.json
```
```bash
python3 scripts/quote_card.py --demo
```

Навык работает офлайн, только стандартная библиотека Python 3.12, без API-ключей и сети.

## Состав

- `SKILL.md` — описание навыка и сценарии применения;
- `SKILL.en.md` — английская версия;
- `scripts/quote_card.py` — рабочий скрипт;
- `examples/demo.md` — пример входа и выхода;
- `server.json` — манифест MCP.

## Лицензия

MIT, см. [LICENSE](LICENSE).