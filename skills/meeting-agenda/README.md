# Meeting Agenda — повестка встречи

Собирает таймингованную повестку встречи: пункты, минуты на каждый, вставки перерывов, общий бюджет времени и проверка переполнения.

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
- `--input INPUT, -i INPUT`
- `--start START         время начала ЧЧ:ММ`
- `--break-after BREAK_AFTER`
- `--break-minutes BREAK_MINUTES`
- `--limit LIMIT         лимит общего времени, мин`
- `--out OUT             файл для повестки`
- `--json`
- `--demo`
- `--self-test`

## Установка

```bash
npm install -g @szhmi/meeting-agenda-spru
meeting-agenda-spru --help
```

Подробности — в `INSTALL.md`.

## Использование

```bash
python3 scripts/meeting_agenda.py --input agenda.csv --start 10:00
```
```bash
python3 scripts/meeting_agenda.py --input agenda.csv --break-after 3 --break-minutes 10 --limit 60
```
```bash
python3 scripts/meeting_agenda.py --demo
```

Навык работает офлайн, только стандартная библиотека Python 3.12, без API-ключей и сети.

## Состав

- `SKILL.md` — описание навыка и сценарии применения;
- `SKILL.en.md` — английская версия;
- `scripts/meeting_agenda.py` — рабочий скрипт;
- `examples/demo.md` — пример входа и выхода;
- `server.json` — манифест MCP.

## Лицензия

MIT, см. [LICENSE](LICENSE).