# markdown-toc — пример

<!-- toc -->
- [Вход](#вход)
- [Демо](#демо)
- [Самопроверка](#самопроверка)
<!-- /toc -->


## Вход

```bash
python3 scripts/markdown_toc.py --file doc.md --insert
python3 scripts/markdown_toc.py --dir docs/ --out toc.md
```

## Демо

```bash
python3 scripts/markdown_toc.py --demo
```

Скрипт работает офлайн, только со стандартной библиотекой Python 3.12.

## Самопроверка

```bash
python3 scripts/markdown_toc.py --self-test
```

Ожидаемый вывод: `PASS N/N` и код выхода 0.