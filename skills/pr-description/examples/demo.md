# pr-description — пример

## Вход

```bash
python3 scripts/pr_description.py --input meta.json --out DESCRIPTION.md
python3 scripts/pr_description.py --scan ./project --check DESCRIPTION.md
```

## Демо

```bash
python3 scripts/pr_description.py --demo
```

Скрипт работает офлайн, только со стандартной библиотекой Python 3.12.

## Самопроверка

```bash
python3 scripts/pr_description.py --self-test
```

Ожидаемый вывод: `PASS N/N` и код выхода 0.
