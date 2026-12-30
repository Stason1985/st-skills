# newsletter-draft — пример

## Вход

```bash
python3 scripts/newsletter_draft.py --input issue.json --out letter.md
python3 scripts/newsletter_draft.py --input issue.json --html letter.html --check
```

## Демо

```bash
python3 scripts/newsletter_draft.py --demo
```

Скрипт работает офлайн, только со стандартной библиотекой Python 3.12.

## Самопроверка

```bash
python3 scripts/newsletter_draft.py --self-test
```

Ожидаемый вывод: `PASS N/N` и код выхода 0.
