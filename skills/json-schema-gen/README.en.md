# Генератор JSON Schema — json-schema-gen

S.T. skill from the "Разработка" block (dev).

Строит JSON Schema из примера JSON или из шапки CSV и проверяет данные по этой схеме, подсвечивая несовпадения типов и обязательность полей.

## Features

- вывод схемы из примера JSON с угадыванием типов и вложенности
- вывод схемы по колонкам CSV
- проверка JSON-файла по схеме: типы, обязательные поля, лишние поля
- генерация Python-словаря и TypeScript-типа из схемы

## Install

```bash
cp -r json-schema-gen ~/.agents/skills/
python3 json-schema-gen/scripts/json_schema_gen.py --self-test
```

## Examples

```bash
python3 scripts/json_schema_gen.py --input example.json --out schema.json
python3 scripts/json_schema_gen.py --input example.json --validate payload.json
```

## License

MIT
