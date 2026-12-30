# Демо: API Client Gen — генератор клиента

## Запуск

```bash
python3 scripts/api_client_gen.py --demo
```

Скрипт печатает демонстрационный разбор: обработанный вход, найденные
соответствия или замечания и итоговый результат. Сеть не используется.

## Пример данных

Пример входных данных и описание формата — в `SKILL.md`
и в разделе «Пример данных» этого файла.

## Реальный запуск

```bash
python3 scripts/api_client_gen.py --spec openapi.json --list
```
```bash
python3 scripts/api_client_gen.py --spec openapi.json --out client.py --class-name ApiClient
```
```bash
python3 scripts/api_client_gen.py --spec openapi.json --package api_client
```

## Код выхода

0 — успех; 2 — в спецификации нет операций; 1 — ошибка ввода
