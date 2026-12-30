# Маскировка персональных данных — pii-redactor

Навык S.T. из блока «Разработка» (dev).

Находит и маскирует персональные данные в тексте и выгрузках: телефоны, e-mail, паспортные данные, карты, СНИЛС, ИНН и адреса.

## Возможности

- детект телефонов, e-mail, паспорта РФ, карт, СНИЛС, ИНН, адресов и имён-в-паспорте
- маскирование с сохранением формата (первые и последние цифры)
- разные режимы: mask, detect, hash (замена на хэш)
- JSON-вывод списка найденных совпадений
- замена в файлах и вывод в stdout

## Установка

```bash
cp -r pii-redactor ~/.agents/skills/
python3 pii-redactor/scripts/pii_redactor.py --self-test
```

## Примеры

```bash
python3 scripts/pii_redactor.py --file text.md --mode mask --out clean.md
python3 scripts/pii_redactor.py --file text.md --mode detect --json
```

## Документы

- `SKILL.md` — описание навыка для агента
- `scripts/pii_redactor.py` — рабочий скрипт (Python 3.12, только стандартная библиотека)
- `examples/demo.md` — пример входа и выхода
- `INSTALL.md` — установка и запуск

## Лицензия

MIT
