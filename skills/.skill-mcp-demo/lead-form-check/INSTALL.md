# Установка Lead Form Check

## Вариант 1. skills-инсталлер

```bash
npx -y skills add Stason1985/lead-form-check
```

## Вариант 2. Вручную

```bash
git clone https://github.com/Stason1985/lead-form-check.git
cd lead-form-check
python3 skills/lead-form-check/scripts/lead-form-check.py --demo
```

## Вариант 3. MCP (stdio)

```json
{
  "mcpServers": {
    "lead-form-check": {
      "command": "python3",
      "args": ["lead-form-check/skills/lead-form-check/scripts/lead-form-check_server.py"]
    }
  }
}
```

## Проверка

```bash
python3 skills/lead-form-check/scripts/lead-form-check.py --help
python3 skills/lead-form-check/scripts/lead-form-check.py --demo
```

Если демо отработало — установка прошла.
