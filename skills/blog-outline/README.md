# Blog Outline — каркас статьи

Собирает структуру статьи: заголовки, подпункты и распределение слов по блокам на основе темы и ключевых слов.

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
- `--topic TOPIC         тема статьи`
- `--keywords KEYWORDS   ключевые слова через запятую`
- `--sections SECTIONS   число разделов (3-7)`
- `--total-words TOTAL_WORDS`
- `--input INPUT         JSON-файл с полями topic, keywords, sections,`
- `--out OUT             файл для сохранения плана (md)`
- `--json                вывести JSON`
- `--demo`
- `--self-test`

## Установка

```bash
npm install -g @szhmi/blog-outline-spru
blog-outline-spru --help
```

Подробности — в `INSTALL.md`.

## Использование

```bash
python3 scripts/blog_outline.py --topic «Новостройки» --keywords новостройки,ипотека
```
```bash
python3 scripts/blog_outline.py --topic «ЖК» --sections 5 --json
```
```bash
python3 scripts/blog_outline.py --demo
```

Навык работает офлайн, только стандартная библиотека Python 3.12, без API-ключей и сети.

## Состав

- `SKILL.md` — описание навыка и сценарии применения;
- `SKILL.en.md` — английская версия;
- `scripts/blog_outline.py` — рабочий скрипт;
- `examples/demo.md` — пример входа и выхода;
- `server.json` — манифест MCP.

## Лицензия

MIT, см. [LICENSE](LICENSE).