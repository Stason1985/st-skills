# pii-redactor — пример

## Вход

```bash
python3 scripts/pii_redactor.py --file text.md --mode mask --out clean.md
python3 scripts/pii_redactor.py --file text.md --mode detect --json
```

## Демо

```bash
python3 scripts/pii_redactor.py --demo
```

Скрипт работает офлайн, только со стандартной библиотекой Python 3.12.

## Самопроверка

```bash
python3 scripts/pii_redactor.py --self-test
```

Ожидаемый вывод: `PASS N/N` и код выхода 0.
