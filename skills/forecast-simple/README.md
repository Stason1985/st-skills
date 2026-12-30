# Простой прогноз ряда

Строит простой прогноз по числовому ряду из CSV: линейный тренд, скользящее среднее, экспоненциальное сглаживание, доверительный интервал и ошибка на отложенной выборке.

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

- методы: linear (МНК), moving (скользящее среднее), exp (сглаживание)
- доверительный интервал для линейного тренда
- MAPE на отложенной выборке (последние две точки)
- вывод в JSON и запись в файл

## Установка

```bash
npm install -g @szhmi/forecast-simple-spru
forecast-simple-spru --help
```

Подробности — в [INSTALL.md](INSTALL.md).

## Использование

```bash
python3 scripts/forecast_simple.py --input data.csv --column revenue --periods 3
```
```bash
python3 scripts/forecast_simple.py --input data.csv --column revenue --method moving --window 3 --json
```
```bash
python3 scripts/forecast_simple.py --input data.csv --column revenue --out forecast.json
```

Навык работает офлайн, только стандартная библиотека Python 3.12, без API-ключей и сети.

## Состав

- `SKILL.md` — описание навыка и сценарии применения;
- `SKILL.en.md` — английская версия;
- `scripts/forecast_simple.py` — рабочий скрипт;
- `examples/demo.md` — пример входа и выхода;
- `server.json` — манифест MCP.

## Код выхода

0 — успех; 1 — ошибка ввода; 2 — найдены проблемы.

## Лицензия

MIT, файл `LICENSE`.