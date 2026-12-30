# Демо: Secrets Scan — поиск секретов

## Запуск

```bash
python3 scripts/secrets_scan.py --demo
```

Скрипт печатает демонстрационный разбор: обработанный вход, найденные
соответствия или замечания и итоговый результат. Сеть не используется.

## Пример данных

Пример входных данных и описание формата — в `SKILL.md`
и в разделе «Пример данных» этого файла.

## Реальный запуск

```bash
python3 scripts/secrets_scan.py --dir ./src
```
```bash
python3 scripts/secrets_scan.py --dir . --ext .env .py --json
```
```bash
python3 scripts/secrets_scan.py --demo
```

## Код выхода

0 — критичных находок нет; 2 — найдены критичные находки; 1 — ошибка ввода
