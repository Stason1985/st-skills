# svg-icon-gen — пример

## Демо без своих файлов

```bash
python3 scripts/svg_icon_gen.py --demo
```

Скрипт печатает детерминированный пример и завершается с кодом 0.

## Работа на своих данных

```bash
python3 scripts/svg_icon_gen.py --shape circle --size 64 --out icon.svg
```
```bash
python3 scripts/svg_icon_gen.py --shape arrow --fill '#f5c518' --stroke '#111111'
```
```bash
python3 scripts/svg_icon_gen.py --list-shapes
```

## Самопроверка

```bash
python3 scripts/svg_icon_gen.py --self-test
```

Ожидаемый вывод: строка `PASS N/N` и код выхода 0.

Скрипт работает офлайн, только со стандартной библиотекой Python 3.12.
