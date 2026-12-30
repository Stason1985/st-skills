# Маскировка персональных данных — pii-redactor

S.T. skill from the "Разработка" block (dev).

Находит и маскирует персональные данные в тексте и выгрузках: телефоны, e-mail, паспортные данные, карты, СНИЛС, ИНН и адреса.

## Features

- детект телефонов, e-mail, паспорта РФ, карт, СНИЛС, ИНН, адресов и имён-в-паспорте
- маскирование с сохранением формата (первые и последние цифры)
- разные режимы: mask, detect, hash (замена на хэш)
- JSON-вывод списка найденных совпадений
- замена в файлах и вывод в stdout

## Install

```bash
cp -r pii-redactor ~/.agents/skills/
python3 pii-redactor/scripts/pii_redactor.py --self-test
```

## Examples

```bash
python3 scripts/pii_redactor.py --file text.md --mode mask --out clean.md
python3 scripts/pii_redactor.py --file text.md --mode detect --json
```

## License

MIT
