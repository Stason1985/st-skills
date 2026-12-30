# style-guide — пример

## Вход

```bash
python3 scripts/style_guide.py --build rules.json --out style-guide.md
python3 scripts/style_guide.py --check text.md --rules rules.json
```

## Демо

```bash
python3 scripts/style_guide.py --demo
```

Скрипт работает офлайн, только со стандартной библиотекой Python 3.12.

## Самопроверка

```bash
python3 scripts/style_guide.py --self-test
```

Ожидаемый вывод: `PASS N/N` и код выхода 0.
