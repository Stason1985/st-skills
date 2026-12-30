# Демо: Prompt Template — шаблоны промптов

## Запуск

```bash
python3 scripts/prompt_template.py --demo
```

Скрипт печатает демонстрационный разбор: обработанный вход, найденные
соответствия или замечания и итоговый результат. Сеть не используется.

## Пример данных

Пример входных данных и описание формата — в `SKILL.md`
и в разделе «Пример данных» этого файла.

## Реальный запуск

```bash
python3 scripts/prompt_template.py --file template.json --list-vars
```
```bash
python3 scripts/prompt_template.py --file template.json --vars vars.json --render prompt.md
```
```bash
python3 scripts/prompt_template.py --demo
```

## Код выхода

0 — шаблон валиден; 2 — в шаблоне есть ошибки; 1 — ошибка ввода
