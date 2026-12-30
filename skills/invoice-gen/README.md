# Генератор счёта — invoice-gen

Навык S.T. из блока «Документы и отчёты» (docs).

Формирует счёт и КП по позициям: нумерация строк, суммы, НДС, итог, реквизиты — в Markdown, HTML и JSON.

## Возможности

- счёт из JSON-позиций: количество, цена, скидка, НДС
- проверка арифметики по каждой строке и по итогу
- экспорт в Markdown, HTML и JSON
- нумерация позиций и итоговые строки
- шаблон реквизитов клиента и исполнителя

## Установка

```bash
cp -r invoice-gen ~/.agents/skills/
python3 invoice-gen/scripts/invoice_gen.py --self-test
```

## Примеры

```bash
python3 scripts/invoice_gen.py --input items.json --out invoice.md
python3 scripts/invoice_gen.py --input items.json --html invoice.html --json invoice.json
```

## Документы

- `SKILL.md` — описание навыка для агента
- `scripts/invoice_gen.py` — рабочий скрипт (Python 3.12, только стандартная библиотека)
- `examples/demo.md` — пример входа и выхода
- `INSTALL.md` — установка и запуск

## Лицензия

MIT
