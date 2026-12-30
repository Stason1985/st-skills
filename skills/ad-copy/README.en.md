# Ad Copy — ad copy variants

Generates ad copy variants for platform formats: Telegram, Avito, Instagram, a short post and a call script. Builds the text from the property data, respects length limits and checks banned wording, unnecessary personal pronouns, and the presence of price, phone and address. Use to prepare listings. Works offline.

## Features

- Пять форматов: telegram, avito, instagram, short, call
- Собирает текст из данных объекта: цена, площадь, адрес, особенности, телефон, домен
- Соблюдает лимит длины для каждого формата
- Проверяет запрещённые слова и личные местоимения в тексте
- Код выхода 2, если в варианте есть нарушения

## Install

Copy the skill folder and run the script:

```bash
python3 scripts/ad_copy.py --demo
```

See `INSTALL.md` for details.

## Usage

```bash
python3 scripts/ad_copy.py --file offer.json --format telegram --variants 3
```
```bash
python3 scripts/ad_copy.py --file offer.json --format all --out copy.md
```
```bash
python3 scripts/ad_copy.py --demo
```

## Exit codes

0 — все варианты без нарушений; 2 — есть варианты с замечаниями; 1 — ошибка ввода

## License

MIT. See `LICENSE`.
