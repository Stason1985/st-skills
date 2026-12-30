# Генератор robots.txt — robots-gen

Навык S.T. из блока «Сайт и SEO» (web).

Генерирует robots.txt с правилами Allow/Disallow, запретом служебных путей и ссылкой на sitemap, а также проверяет существующий файл.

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

- генерация robots.txt из набора правил
- шаблоны закрытия служебных путей и лид-страниц
- проверка существующего robots.txt: правила, sitemap, лишние пробелы
- разбор правил в структурированный вид

## Установка

```bash
cp -r robots-gen ~/.agents/skills/
python3 robots-gen/scripts/robots_gen.py --self-test
```

## Примеры

```bash
python3 scripts/robots_gen.py --out robots.txt --sitemap https://example.com/sitemap.xml
python3 scripts/robots_gen.py --check robots.txt
```

## Документы

- `SKILL.md` — описание навыка для агента
- `scripts/robots_gen.py` — рабочий скрипт (Python 3.12, только стандартная библиотека)
- `examples/demo.md` — пример входа и выхода
- `INSTALL.md` — установка и запуск

## Лицензия

MIT