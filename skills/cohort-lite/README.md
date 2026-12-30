# Когорты (лайт) — cohort-lite

Навык S.T. из блока «Данные и аналитика» (data).

Считает когорты по дате регистрации и удержание по периодам: таблица «месяц когорты × период» с долями активных.

## Возможности

- определение когорты по месяцу регистрации
- расчёт удержания по периодам (день/неделя/месяц на выбор)
- таблица в Markdown и в CSV
- средние и итоговые доли по строкам и столбцам

## Установка

```bash
cp -r cohort-lite ~/.agents/skills/
python3 cohort-lite/scripts/cohort_lite.py --self-test
```

## Примеры

```bash
python3 scripts/cohort_lite.py --file users.csv --registration reg_date --activity activity_date
python3 scripts/cohort_lite.py --file users.csv --registration reg_date --activity activity_date --out cohort.csv
```

## Документы

- `SKILL.md` — описание навыка для агента
- `scripts/cohort_lite.py` — рабочий скрипт (Python 3.12, только стандартная библиотека)
- `examples/demo.md` — пример входа и выхода
- `INSTALL.md` — установка и запуск

## Лицензия

MIT
