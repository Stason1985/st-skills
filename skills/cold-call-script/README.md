# Скрипт холодного звонка — cold-call-script

Навык S.T. из блока «Лиды и продажи» (lead).

Генерирует скрипт холодного звонка под сегмент: структура разговора, вопросы, ветки от возражений и follow-up-касания.

## Возможности

- структура звонка: приветствие, выявление потребности, предложение, договорённость
- ветки ответов на типовые возражения по сегменту
- вопросы-квалификаторы
- тайминг этапов разговора
- шаблоны follow-up: письмо, сообщение, звонок через N дней

## Установка

```bash
cp -r cold-call-script ~/.agents/skills/
python3 cold-call-script/scripts/cold_call_script.py --self-test
```

## Примеры

```bash
python3 scripts/cold_call_script.py --segment b2b --out script.md
python3 scripts/cold_call_script.py --segment b2c --json
```

## Документы

- `SKILL.md` — описание навыка для агента
- `scripts/cold_call_script.py` — рабочий скрипт (Python 3.12, только стандартная библиотека)
- `examples/demo.md` — пример входа и выхода
- `INSTALL.md` — установка и запуск

## Лицензия

MIT
