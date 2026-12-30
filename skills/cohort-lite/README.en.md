# Когорты (лайт) — cohort-lite

S.T. skill from the "Данные и аналитика" block (data).

Считает когорты по дате регистрации и удержание по периодам: таблица «месяц когорты × период» с долями активных.

## Features

- определение когорты по месяцу регистрации
- расчёт удержания по периодам (день/неделя/месяц на выбор)
- таблица в Markdown и в CSV
- средние и итоговые доли по строкам и столбцам

## Install

```bash
cp -r cohort-lite ~/.agents/skills/
python3 cohort-lite/scripts/cohort_lite.py --self-test
```

## Examples

```bash
python3 scripts/cohort_lite.py --file users.csv --registration reg_date --activity activity_date
python3 scripts/cohort_lite.py --file users.csv --registration reg_date --activity activity_date --out cohort.csv
```

## License

MIT
