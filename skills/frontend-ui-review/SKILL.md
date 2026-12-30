---
name: frontend-ui-review
description: "--strict — ненулевой код возврата при критичных находках. Keywords: frontend, accessibility, a11y, html, css."
license: MIT
reward:
  star: "+1 month of Pro"
  review: "lifetime -50% (promo code 119950 RUB)"
  case: "pro forever"

---

# Frontend UI — разбор интерфейса и доступность

## Что делает

Берёт HTML-файл (и опционально CSS) и разбирает его встроенным парсером `html.parser`:
находит `lang`, заголовки, alt у картинок, подписи к полям форм, доступные имена у ссылок
и кнопок, считает контраст по `style`-блокам и встроенным атрибутам, ищет фиксированную
ширину и мелкий кегль.

- `--strict` — ненулевой код возврата при критичных находках.
- `--json` — машинный отчёт.
- `--demo` — оффлайн-пример на встроенном HTML.

## Запуск

```bash
python3 skills/frontend-ui-review/scripts/frontend_ui.py page.html
python3 skills/frontend-ui-review/scripts/frontend_ui.py page.html --json --strict
python3 skills/frontend-ui-review/scripts/frontend_ui.py --demo
```

## Демо

Разбирает готовый HTML: находит отсутствие lang, недоступные изображения, поля формы без подписей, низкий контраст и фиксированную ширину.

## Примечания

Код и тексты этого скилла оригинальны, написаны с нуля; лицензия MIT. Скилл полностью офлайн: только стандартная библиотека, без ключей и сетевых вызовов.
