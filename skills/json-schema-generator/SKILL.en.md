---
name: json-schema-generator
description: Строит JSON Schema из примера JSON или из шапки CSV и проверяет данные по этой схеме, подсвечивая несовпадения типов и обязательность полей. Use it for tasks from the "Разработка" block.
license: MIT
---

# Генератор JSON Schema (json-schema-generator)

## When to use

- нужно описать формат ответа API или выгрузки
- есть CSV с шапкой, а нужен контракт по полям
- данные надо проверить по схеме до загрузки

## How to use

```bash
python3 scripts/json_schema_gen.py --input example.json --out schema.json
```

```bash
python3 scripts/json_schema_gen.py --input example.json --validate payload.json
```

```bash
python3 scripts/json_schema_gen.py --self-test
```

## What it does

| Feature | Status |
|---|---|
| вывод схемы из примера JSON с угадыванием типов и вложенности | implemented |
| вывод схемы по колонкам CSV | implemented |
| проверка JSON-файла по схеме: типы, обязательные поля, лишние поля | implemented |
| генерация Python-словаря и TypeScript-типа из схемы | implemented |

## Exit codes

| Code | Meaning |
|---|---|
| 0 | success |
| 1 | bad input or missing file |
| 2 | problems found |

## Limits

- типы выводятся по примеру, а не по спецификации
- проверка ограничений (minLength, pattern) не выполняется
- schema — черновик, требует ревью человеком

Portfolio block: dev — Разработка.
