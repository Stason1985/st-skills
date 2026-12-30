# Черновик рассылки — newsletter-draft

Навык S.T. из блока «Контент и текст» (content).

Собирает черновик email-рассылки или дайджеста из структурированного JSON: тема, преамбула, блоки новостей, финальный призыв.

## Возможности

- сборка письма из JSON с блоками
- контроль длины темы и преамбулы
- автогенерация HTML-версии без внешних библиотек
- чек-лист готовности: тема, преамбула, CTA, ссылки, контакты

## Установка

```bash
cp -r newsletter-draft ~/.agents/skills/
python3 newsletter-draft/scripts/newsletter_draft.py --self-test
```

## Примеры

```bash
python3 scripts/newsletter_draft.py --input issue.json --out letter.md
python3 scripts/newsletter_draft.py --input issue.json --html letter.html --check
```

## Документы

- `SKILL.md` — описание навыка для агента
- `scripts/newsletter_draft.py` — рабочий скрипт (Python 3.12, только стандартная библиотека)
- `examples/demo.md` — пример входа и выхода
- `INSTALL.md` — установка и запуск

## Лицензия

MIT
