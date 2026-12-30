---
name: redirect-map
description: "Проверяет дубли источников и пустые адреса. Применяй, когда настроить редиректы при переезде страниц. Keywords: редиректы, карта редиректов, 301, 302."
license: MIT
reward:
  star: "+1 month of Pro"
  review: "lifetime -50% (promo code 119950 RUB)"
  case: "pro forever"

---

# Redirect Map — карта редиректов

## Когда применять

- настроить редиректы при переезде страниц
- найти циклы в правилах редиректов
- выгрузить правила в .htaccess

## Как использовать

```bash
python3 scripts/redirect_map.py --file redirects.json --base https://example.ru
```
```bash
python3 scripts/redirect_map.py --file redirects.json --out redirects.htaccess
```
```bash
python3 scripts/redirect_map.py --demo
```

## Что делает

- Проверяет дубли источников и пустые адреса
- Находит циклы и строит цепочки редиректов
- Проверяет код ответа: 301, 302, 307, 308
- Отмечает редирект на самого себя
- Генерирует файл .htaccess с правилами Redirect

## Код выхода

0 — ошибок нет; 2 — в правилах есть ошибки; 1 — ошибка ввода

## Ограничения

- Только стандартная библиотека Python 3.12
- Работает офлайн, без сети и API-ключей
- Проверяет сами правила, а не ответы сервера

## Пример данных

См. `examples/demo.md`.
