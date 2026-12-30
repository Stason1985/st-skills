# Prompt Template — prompt templates

Builds and validates prompt templates: reads JSON with role, task, context, answer format, steps, examples and constraints, finds {name} variables, substitutes values and checks the template for completeness. Writes the assembled prompt to a file. Use to reuse one workflow across many prompts. Works offline.

## Free, forever

The Free tier is open to everyone, forever — no key, no card. A star and a review are
not a paywall, they are a bonus on top:

| Action | What you get | How it is verified |
|---|---|---|
| ⭐ GitHub star | +1 month of Pro (all skills and recipes) | automatically, in 2 seconds |
| 📝 Catalogue review or a case post | Lifetime at 50 % off — a 9 950 ₽ promo code | manually: link or screenshot |
| 🐛 Case study or bug report | Pro forever | manually: an issue or a public case |

Claim a bonus: https://st-skills.ru/reward/
Repository: https://github.com/Stason1985/st-skills

## Features

- Читает блоки: роль, задача, контекст, формат ответа, шаги, примеры, ограничения
- Находит переменные в фигурных скобках и объявленные в vars
- Подставляет значения и показывает незакрытые переменные
- Проверяет полноту шаблона и выдаёт ошибки и предупреждения
- Собирает готовый промпт в Markdown-файл

## Install

Copy the skill folder and run the script:

```bash
python3 scripts/prompt_template.py --demo
```

See `INSTALL.md` for details.

## Usage

```bash
python3 scripts/prompt_template.py --file template.json --list-vars
```
```bash
python3 scripts/prompt_template.py --file template.json --vars vars.json --render prompt.md
```
```bash
python3 scripts/prompt_template.py --demo
```

## Exit codes

0 — шаблон валиден; 2 — в шаблоне есть ошибки; 1 — ошибка ввода

## License

MIT. See `LICENSE`.