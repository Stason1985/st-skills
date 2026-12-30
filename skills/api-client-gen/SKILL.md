---
name: api-client-gen
description: Генерирует Python-клиент по спецификации OpenAPI 3: собирает операции и параметры, печатает список эндпоинтов, создаёт модуль с классом клиента на urllib или целый пакет с __init__.py, client.py и example.py. Используй, чтобы не писать клиент руками. Работает офлайн.
license: MIT
---

# API Client Gen — генератор клиента

## Когда применять

- получить клиент по готовой спецификации
- посмотреть список эндпоинтов API
- заменить рукописный HTTP-клиент

## Как использовать

```bash
python3 scripts/api_client_gen.py --spec openapi.json --list
```
```bash
python3 scripts/api_client_gen.py --spec openapi.json --out client.py --class-name ApiClient
```
```bash
python3 scripts/api_client_gen.py --spec openapi.json --package api_client
```

## Что делает

- Читает OpenAPI 3 в JSON и собирает операции с параметрами
- Переводит имена операций в snake_case для имён методов
- Печатает список эндпоинтов без генерации кода
- Создаёт модуль или пакет с клиентом на urllib.request
- Код генерируется без внешних зависимостей

## Код выхода

0 — успех; 2 — в спецификации нет операций; 1 — ошибка ввода

## Ограничения

- Только стандартная библиотека Python 3.12
- Работает офлайн, без сети и API-ключей
- Поддерживается OpenAPI 3 в JSON, YAML нужно конвертировать

## Пример данных

См. `examples/demo.md`.
