# json-schema-gen — пример

## Вход

```bash
python3 scripts/json_schema_gen.py --input example.json --out schema.json
python3 scripts/json_schema_gen.py --input example.json --validate payload.json
```

## Демо

```bash
python3 scripts/json_schema_gen.py --demo
```

Скрипт работает офлайн, только со стандартной библиотекой Python 3.12.

## Самопроверка

```bash
python3 scripts/json_schema_gen.py --self-test
```

Ожидаемый вывод: `PASS N/N` и код выхода 0.
