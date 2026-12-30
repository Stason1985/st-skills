# cohort-lite — пример

## Вход

```bash
python3 scripts/cohort_lite.py --file users.csv --registration reg_date --activity activity_date
python3 scripts/cohort_lite.py --file users.csv --registration reg_date --activity activity_date --out cohort.csv
```

## Демо

```bash
python3 scripts/cohort_lite.py --demo
```

Скрипт работает офлайн, только со стандартной библиотекой Python 3.12.

## Самопроверка

```bash
python3 scripts/cohort_lite.py --self-test
```

Ожидаемый вывод: `PASS N/N` и код выхода 0.
