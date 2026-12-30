# i18n-audit — пример

## Вход

```bash
python3 scripts/i18n_audit.py --file page.txt --locale ru
python3 scripts/i18n_audit.py --file page.txt --json
```

## Демо

```bash
python3 scripts/i18n_audit.py --self-test
```

Скрипт работает офлайн, только со стандартной библиотекой Python 3.12.

## Самопроверка

```bash
python3 scripts/i18n_audit.py --self-test
```

Ожидаемый вывод: `PASS N/N` и код выхода 0.
