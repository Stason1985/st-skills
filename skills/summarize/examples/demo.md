# Демо: Summarize — выжимка текста

## Запуск

```bash
python3 scripts/summarize.py --demo
```

Скрипт печатает демонстрационный разбор: обработанный вход, найденные
соответствия или замечания и итоговый результат. Сеть не используется.

## Пример данных

Пример входных данных и описание формата — в `SKILL.md`
и в разделе «Пример данных» этого файла.

## Реальный запуск

```bash
python3 scripts/summarize.py --text doc.txt --sentences 5
```
```bash
python3 scripts/summarize.py --text doc.txt --outline --out summary.md
```
```bash
python3 scripts/summarize.py --demo
```

## Код выхода

0 — успех; 2 — в тексте не нашлось подходящих предложений; 1 — ошибка ввода
