# Lead Form Check

Проверка формы заявки: обязательные поля, подписи, отправка Собственный офлайн-скилл: стандартная библиотека Python 3.12, без внешних API и секретов.

## Установка

```bash
npx -y skills add Stason1985/lead-form-check
```

или вручную: скопируй `skills/lead-form-check` в `~/.claude/skills/lead-form-check/` и проверь:

```bash
python3 skills/lead-form-check/scripts/lead-form-check.py --help
python3 skills/lead-form-check/scripts/lead-form-check.py --demo
```

## MCP-сервер

- Транспорт: stdio (JSON-RPC 2.0), без ключей и без сети.
- Запуск: `python3 skills/lead-form-check/scripts/lead-form-check_server.py`
- Имя в реестре MCP: `io.github.Stason1985/lead-form-check`

## Требования

Python 3.12, стандартная библиотека. Сеть не нужна.

## Лицензия

MIT © Stas Shakun / S.T.
