# Генератор JSON Schema — json-schema-gen

Навык S.T. из блока «Разработка» (dev).

Строит JSON Schema из примера JSON или из шапки CSV и проверяет данные по этой схеме, подсвечивая несовпадения типов и обязательность полей.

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

- вывод схемы из примера JSON с угадыванием типов и вложенности
- вывод схемы по колонкам CSV
- проверка JSON-файла по схеме: типы, обязательные поля, лишние поля
- генерация Python-словаря и TypeScript-типа из схемы

## Установка

```bash
cp -r json-schema-gen ~/.agents/skills/
python3 json-schema-gen/scripts/json_schema_gen.py --self-test
```

## Примеры

```bash
python3 scripts/json_schema_gen.py --input example.json --out schema.json
python3 scripts/json_schema_gen.py --input example.json --validate payload.json
```

## Документы

- `SKILL.md` — описание навыка для агента
- `scripts/json_schema_gen.py` — рабочий скрипт (Python 3.12, только стандартная библиотека)
- `examples/demo.md` — пример входа и выхода
- `INSTALL.md` — установка и запуск

## Лицензия

MIT