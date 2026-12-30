# Демо: Redirect Map — карта редиректов

## Запуск

```bash
python3 scripts/redirect_map.py --demo
```

Скрипт печатает демонстрационный разбор: обработанный вход, найденные
соответствия или замечания и итоговый результат. Сеть не используется.

## Пример данных

Пример входных данных и описание формата — в `SKILL.md`
и в разделе «Пример данных» этого файла.

## Реальный запуск

```bash
python3 scripts/redirect_map.py --file redirects.json --base https://example.ru
```
```bash
python3 scripts/redirect_map.py --file redirects.json --out redirects.htaccess
```
```bash
python3 scripts/redirect_map.py --demo
```

## Код выхода

0 — ошибок нет; 2 — в правилах есть ошибки; 1 — ошибка ввода
