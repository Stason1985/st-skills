# Пример: Lead Form Check

Вход:

```
Имя: Стас; Телефон: +7 900 000-00-00
```

Команда:

```bash
python3 skills/lead-form-check/scripts/lead-form-check.py --text "Имя: Стас; Телефон: +7 900 000-00-00" --json
```

Ожидаемый результат: JSON с полями `skill`, `input_chars` и `output`.
