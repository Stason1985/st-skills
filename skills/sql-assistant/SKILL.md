---
name: sql-assistant
description: 'Read-only SQL assistant for AI agents: builds a safe SELECT query and explains the execution plan from a database schema (DDL, table list or CSV) and a natural-language question; INSERT, UPDATE, DELETE and DDL are rejected with an explanation. Keywords: sql, query, select, schema, sqlite, postgres, read-only, database, table, aggregate, explain, text-to-sql, безопасный запрос, база данных, схема, агрегат, сводка, посчитать по таблице. Use when asked to write SQL from a schema, to count a total or aggregate by column, to check that a query changes nothing, or when an agent is about to run an UPDATE, DELETE or DROP on someone else''s table. Русский и английский.'
---

# SQL-ассистент

Строит SQL по схеме БД и вопросу. Работает локально, без API-ключей.

## Когда применять

- Есть DDL/схема и вопрос: «сколько заказов оплачено по городам», «сумма по статусам».
- Нужно проверить, что запрос к неизвестной БД ничего не меняет.
- Агент собирается сделать `UPDATE`/`DELETE`/`DROP` по чужой таблице — сначала сгенерируй read-only SELECT.

## Как использовать

### Вариант 1: локально (рекомендуется, без сети)

```bash
npx sql-assistant-spru --schema schema.sql --question "Сколько заказов в статусе paid по городам?" --execute
```

Флаги:

| Флаг | Что делает |
|---|---|
| `--schema <файл>` | DDL, список таблиц или CSV |
| `--question "<текст>"` | вопрос на естественном языке |
| `--dialect sqlite\|postgres` | диалект (по умолчанию sqlite) |
| `--format sql\|explain\|json` | формат ответа; `explain` печатает план, `json` — машиночитаемый ответ |
| `--execute` | выполнить SELECT на временной sqlite-базе из схемы (файл не трогается) |
| `--check` | демо-проверка: реальный локальный прогон |

При `--format json` поле `status` бывает `ok`, `needs_clarification` (вопрос неоднозначен — задай уточняющий вопрос пользователю) или `rejected` (запрос изменяет данные).

Тот же движок есть на Python (только стандартная библиотека):

```bash
python3 files/sql_assistant.py --schema schema.sql --question "..." --execute
```

### Вариант 2: через MCP

Если в системе настроен MCP-коннектор `sql-assistant-mcp`, вызови инструмент:

- `sql_assistant` — аргументы: `schema` (текст DDL), `question`, `dialect` (`sqlite`/`postgres`). Возвращает `sql`, `plan`, `columns`, `rows` (при `execute`), `status`.

## Правила безопасности

- **Никогда не отправляй на выполнение запрос, который меняет данные.** Инструмент отклоняет `INSERT`, `UPDATE`, `DELETE`, `DROP`, `CREATE`, `ALTER`, `TRUNCATE`, `REPLACE`, `GRANT`, `REVOKE`, `ATTACH`, `VACUUM`, `PRAGMA`. Если задача требует изменения данных — сначала покажи SELECT-превью и попроси подтверждение.
- Сначала получи схему (`information_schema` / DDL), не выдумывай имена таблиц и колонок.
- Если вопрос неоднозначен (непонятна таблица или колонка агрегата) — спроси уточнение, а не угадывай.
- Не подставляй значения из вопроса в SQL без экранирования одинарных кавычек.
- `--execute` работает только на временной базе, созданной из присланной схемы: файл вашей БД не открывается и не меняется.

## Пример

```bash
$ npx sql-assistant-spru --schema schema.sql --question "Сколько заказов в статусе paid по городам?" --execute
SELECT COUNT(*) AS count
FROM orders
WHERE status = 'paid'
GROUP BY city
Колонки: count
  1
  1
  1
```
