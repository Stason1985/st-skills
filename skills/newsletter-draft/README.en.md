# Черновик рассылки — newsletter-draft

S.T. skill from the "Контент и текст" block (content).

Собирает черновик email-рассылки или дайджеста из структурированного JSON: тема, преамбула, блоки новостей, финальный призыв.

## Features

- сборка письма из JSON с блоками
- контроль длины темы и преамбулы
- автогенерация HTML-версии без внешних библиотек
- чек-лист готовности: тема, преамбула, CTA, ссылки, контакты

## Install

```bash
cp -r newsletter-draft ~/.agents/skills/
python3 newsletter-draft/scripts/newsletter_draft.py --self-test
```

## Examples

```bash
python3 scripts/newsletter_draft.py --input issue.json --out letter.md
python3 scripts/newsletter_draft.py --input issue.json --html letter.html --check
```

## License

MIT
