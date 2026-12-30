# sql-migrate — пример

## Вход

```bash
python3 scripts/sql_migrate.py --spec migration.md
python3 scripts/sql_migrate.py --spec migration.md --json
```

## Демо

```bash
python3 scripts/sql_migrate.py --self-test
```

Скрипт работает офлайн, только со стандартной библиотекой Python 3.12.

## Самопроверка

```bash
python3 scripts/sql_migrate.py --self-test
```

Ожидаемый вывод: `PASS N/N` и код выхода 0.
