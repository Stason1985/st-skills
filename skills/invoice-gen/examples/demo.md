# invoice-gen — пример

## Вход

```bash
python3 scripts/invoice_gen.py --input items.json --out invoice.md
python3 scripts/invoice_gen.py --input items.json --html invoice.html --json invoice.json
```

## Демо

```bash
python3 scripts/invoice_gen.py --demo
```

Скрипт работает офлайн, только со стандартной библиотекой Python 3.12.

## Самопроверка

```bash
python3 scripts/invoice_gen.py --self-test
```

Ожидаемый вывод: `PASS N/N` и код выхода 0.
