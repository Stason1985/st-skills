# Expense Categorize — разбор расходов

Разносит расходы из CSV по категориям по правилам-ключам, суммирует по категориям, отмечает нераспознанные строки и даёт отчёт.

## Возможности

- `-h, --help            show this help message and exit`
- `--input INPUT, -i INPUT`
- `--rules RULES         JSON с правилами категорий`
- `--out OUT             файл для отчёта`
- `--json`
- `--demo`
- `--self-test`

## Установка

```bash
npm install -g @szhmi/expense-categorize-spru
expense-categorize-spru --help
```

Подробности — в `INSTALL.md`.

## Использование

```bash
python3 scripts/expense_categorize.py --input expenses.csv
```
```bash
python3 scripts/expense_categorize.py --input expenses.csv --rules rules.json --json
```
```bash
python3 scripts/expense_categorize.py --demo
```

Навык работает офлайн, только стандартная библиотека Python 3.12, без API-ключей и сети.

## Состав

- `SKILL.md` — описание навыка и сценарии применения;
- `SKILL.en.md` — английская версия;
- `scripts/expense_categorize.py` — рабочий скрипт;
- `examples/demo.md` — пример входа и выхода;
- `server.json` — манифест MCP.

## Лицензия

MIT, см. [LICENSE](LICENSE).
