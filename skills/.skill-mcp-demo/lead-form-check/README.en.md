# Lead Form Check

Проверка формы заявки: обязательные поля, подписи, отправка Offline skill: Python 3.12 standard library only, no external APIs and no secrets.

## Install

```bash
npx -y skills add Stason1985/lead-form-check
```

or copy `skills/lead-form-check` into `~/.claude/skills/lead-form-check/` and check:

```bash
python3 skills/lead-form-check/scripts/lead-form-check.py --help
python3 skills/lead-form-check/scripts/lead-form-check.py --demo
```

## MCP server

- Transport: stdio (JSON-RPC 2.0), no keys, no network.
- Run: `python3 skills/lead-form-check/scripts/lead-form-check_server.py`
- Registry name: `io.github.Stason1985/lead-form-check`

## Requirements

Python 3.12, standard library only. No network required.

## License

MIT © Stas Shakun / S.T.
