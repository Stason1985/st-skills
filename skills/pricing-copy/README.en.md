# Тексты о цене — pricing-copy

S.T. skill from the "Лиды и продажи" block (lead).

Готовит варианты текстов о стоимости под канал (пост, лендинг, скрипт, КП) с оговорками, якорем цены и призывом к действию.

## Features

- генерация вариантов под каналы: пост, лендинг, скрипт, КП
- структура: ценность, якорь, включено в цену, оговорка, CTA
- проверка длины под лимиты канала
- подстановка цены и пересчёт цены за единицу
- выгрузка всех вариантов в Markdown или JSON

## Install

```bash
cp -r pricing-copy ~/.agents/skills/
python3 pricing-copy/scripts/pricing_copy.py --self-test
```

## Examples

```bash
python3 scripts/pricing_copy.py --price 189000 --unit 'за м²' --out price.md
python3 scripts/pricing_copy.py --price 189000 --unit 'за м²' --json
```

## License

MIT
