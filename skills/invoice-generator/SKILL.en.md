---
name: invoice-generator
description: Формирует счёт и КП по позициям: нумерация строк, суммы, НДС, итог, реквизиты — в Markdown, HTML и JSON. Use it for tasks from the "Документы и отчёты" block.
license: MIT
---

# Генератор счёта (invoice-generator)

## When to use

- нужен счёт или коммерческое предложение по списку услуг
- позиции приходят из таблицы или CSV
- надо проверить арифметику итогов до отправки

## How to use

```bash
python3 scripts/invoice_gen.py --input items.json --out invoice.md
```

```bash
python3 scripts/invoice_gen.py --input items.json --html invoice.html --json invoice.json
```

```bash
python3 scripts/invoice_gen.py --self-test
```

## What it does

| Feature | Status |
|---|---|
| счёт из JSON-позиций: количество, цена, скидка, НДС | implemented |
| проверка арифметики по каждой строке и по итогу | implemented |
| экспорт в Markdown, HTML и JSON | implemented |
| нумерация позиций и итоговые строки | implemented |
| шаблон реквизитов клиента и исполнителя | implemented |

## Exit codes

| Code | Meaning |
|---|---|
| 0 | success |
| 1 | bad input or missing file |
| 2 | problems found |

## Limits

- расчёты только в рублях, без валют
- НДС считается одной ставкой на весь документ
- не печатает PDF и не подписывает документ

Portfolio block: docs — Документы и отчёты.
