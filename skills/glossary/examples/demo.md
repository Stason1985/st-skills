# Демо: Glossary — глоссарий терминов

## Запуск

```bash
python3 scripts/glossary.py --demo
```

Скрипт печатает демонстрационный разбор: обработанный вход, найденные
соответствия или замечания и итоговый результат. Сеть не используется.

## Пример данных

Пример входных данных и описание формата — в `SKILL.md`
и в разделе «Пример данных» этого файла.

## Реальный запуск

```bash
python3 scripts/glossary.py --text contract.txt --terms terms.txt --min-count 2
```
```bash
python3 scripts/glossary.py --text contract.txt --out glossary.md
```
```bash
python3 scripts/glossary.py --demo
```

## Код выхода

0 — успех; 2 — термины не найдены; 1 — ошибка ввода
