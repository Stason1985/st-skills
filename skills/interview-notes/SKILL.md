---
name: interview-notes
description: "Разбирает запись интервью на вопросы и ответы, выделяет цитаты и задачи. Keywords: интервью, заметки, цитаты, задачи."
license: MIT
reward:
  star: "+1 month of Pro"
  review: "lifetime -50% (promo code 9950 RUB)"
  case: "pro forever"

---

# Interview Notes — конспект интервью

## Когда применять

- разбирает сырую запись интервью на вопросы и ответы, выделяет цитаты, договорённости и задачи, собирает список уточняющих вопросов.

## Как использовать

```bash
python3 scripts/interview_notes.py --text interview.txt
```
```bash
python3 scripts/interview_notes.py --text interview.txt --out notes.md
```
```bash
python3 scripts/interview_notes.py --demo
```

## Что делает

- `-h, --help     show this help message and exit`
- `--text TEXT    файл с расшифровкой`
- `--input INPUT  синоним --text`
- `--out OUT      файл с конспектом`
- `--json`
- `--demo`
- `--self-test`

## Код выхода

0 — успех; 1 — ошибка ввода (файл не найден или неверные параметры); 2 — нарушения или переполнение, если навык их проверяет.

## Ограничения

- Только стандартная библиотека Python 3.12
- Работает офлайн, без сети и API-ключей
- Текстовый анализ — статистический, без вызова языковой модели

## Пример данных

См. `examples/demo.md`.
