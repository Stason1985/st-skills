# Демо: DOCX Writer — сборка документа

## Запуск

```bash
python3 scripts/docx_writer.py --demo
```

Скрипт печатает демонстрационный разбор: обработанный вход, найденные
соответствия или замечания и итоговый результат. Сеть не используется.

## Пример данных

Пример входных данных и описание формата — в `SKILL.md`
и в разделе «Пример данных» этого файла.

## Реальный запуск

```bash
python3 scripts/docx_writer.py --input doc.txt --output doc.docx
```
```bash
python3 scripts/docx_writer.py --input doc.txt --print-structure
```
```bash
python3 scripts/docx_writer.py --demo
```

## Код выхода

0 — успех; 2 — документ собран, но есть замечания к структуре; 1 — ошибка ввода
