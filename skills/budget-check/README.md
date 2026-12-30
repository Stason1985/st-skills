# Budget Check — сверка бюджета

Сравнивает план и факт по бюджету из CSV: отклонения по статьям, итоги, перерасход и недобор, отчёт в Markdown.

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
- `--tolerance TOLERANCE, -t TOLERANCE`
- `--json`
- `--out OUT             файл для отчёта`
- `--demo`
- `--self-test`

## Установка

```bash
npm install -g @szhmi/budget-check-spru
budget-check-spru --help
```

Подробности — в `INSTALL.md`.

## Использование

```bash
python3 scripts/budget_check.py --input budget.csv --tolerance 5
```
```bash
python3 scripts/budget_check.py --input budget.csv --json --out report.json
```
```bash
python3 scripts/budget_check.py --demo
```

Навык работает офлайн, только стандартная библиотека Python 3.12, без API-ключей и сети.

## Состав

- `SKILL.md` — описание навыка и сценарии применения;
- `SKILL.en.md` — английская версия;
- `scripts/budget_check.py` — рабочий скрипт;
- `examples/demo.md` — пример входа и выхода;
- `server.json` — манифест MCP.

## Лицензия

MIT, см. [LICENSE](LICENSE).