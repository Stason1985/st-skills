# Генератор JSON Schema — json-schema-gen

Навык S.T. из блока «Разработка» (dev).

Строит JSON Schema из примера JSON или из шапки CSV и проверяет данные по этой схеме, подсвечивая несовпадения типов и обязательность полей.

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
