---
name: cold-email
description: 'Cold email outreach copy in Russian: three variants of the same email (short, medium, soft CTA), checks for CTA, stop phrases, spam markers and invented numbers, placeholders instead of made-up facts. Keywords: cold email, cold outreach, outreach, sales copy, prospecting, lead email, first contact, follow-up, письмо клиенту, холодное письмо, холодная рассылка, аутрич, продажа, первый контакт. Use when asked to write a cold email to a stranger, a prospecting letter, a follow-up, or before any bulk cold outreach; also use when the input data is missing facts (price, name, case) and placeholders are needed instead of inventions. Russian language, no invented data. Русский и английский.'
---

# Холодная рассылка RU

Готовит холодные письма на русском языке и проверяет их перед отправкой.

## Когда применять

- Просят написать холодное письмо, письмо незнакомому клиенту, аутрич или follow-up.
- Нужно три варианта одного письма: короткое, среднее и с мягким CTA.
- Проверяют черновик перед рассылкой: CTA, стоп-фразы, спам-маркеры.
- В данных не хватает фактов (цена, имя, кейс) — нужны плейсхолдеры, а не выдумки.

## Как использовать

CLI (Node.js 18+, без зависимостей):

```bash
npx cold-email-spru --check --input письмо.json
npx cold-email-spru --generate --input письмо.json
npx cold-email-spru --demo
```

Вход — JSON:

```json
{
  "recipient": {"name": "Иван", "company": "Ромашка"},
  "sender": {"name": "Пётр", "company": "ТД-Нова"},
  "product": {"name": "лендинг под запуск", "value": "Делаем страницу за 5 дней"},
  "case": "Видел ваш профиль в Instagram",
  "cta": "Ответьте «да» — покажу один пример похожей страницы."
}
```

`--check` — настоящая проверка: разбирает вход, собирает три письма и прогоняет
по ним все правила. Возвращает код 0, если письмо готово, и 1, если есть ошибки.

MCP (если настроен эндпоинт `spru-skills-mcp`):

- `cold_email_generate` — три варианта письма по полям;
- `cold_email_check` — проверка черновика: CTA, стоп-фразы, цифры, длина.

## Что проверяется

| Проверка | Что считается ошибкой |
|---|---|
| CTA | нет призыва к действию, нет глагола действия (ответьте, позвоните…) |
| Стоп-фразы | «уважаемый клиент», «успейте», «гарантируем», «100%», «бесплатно», «акция» и подобные |
| Выдуманные факты | любая цифра в письме, которой нет во входных данных |
| Плейсхолдеры | неизвестные поля заменяются на `[УТОЧНИТЬ: ...]` — ничего не додумывается |
| Капс и эмодзи | слово капсом, эмодзи в деловом письме |
| Длина | письмо слишком длинное для варианта или слишком короткое |

## Правила безопасности

- Никогда не выдумывай факты: цены, сроки, кейсы, имена. Неизвестное — плейсхолдер.
- Не отправляй письмо, пока `--check` не показал «готово к отправке».
- Стоп-фразы убираются, а не маскируются: переформулируй смысл.
- Одно письмо — одно действие. Два CTA в одном письме — ошибка.
- Публикацию и реальную отправку делает человек, не агент.

## Пример

```bash
$ npx cold-email-spru --check --input examples/case-3.json
Проверка письма (cold-email-spru 0.1.1)
Вариантов: 3 | ошибок: 2 | предупреждений: 1 | плейсхолдеров: 1
Вердикт: нужны правки
```

Подробности — `README.md`, примеры — в `examples/`.
