# Генератор счёта — invoice-gen

S.T. skill from the "Документы и отчёты" block (docs).

Формирует счёт и КП по позициям: нумерация строк, суммы, НДС, итог, реквизиты — в Markdown, HTML и JSON.

## Features

- счёт из JSON-позиций: количество, цена, скидка, НДС
- проверка арифметики по каждой строке и по итогу
- экспорт в Markdown, HTML и JSON
- нумерация позиций и итоговые строки
- шаблон реквизитов клиента и исполнителя

## Install

```bash
cp -r invoice-gen ~/.agents/skills/
python3 invoice-gen/scripts/invoice_gen.py --self-test
```

## Examples

```bash
python3 scripts/invoice_gen.py --input items.json --out invoice.md
python3 scripts/invoice_gen.py --input items.json --html invoice.html --json invoice.json
```

## License

MIT
