# Скрипт холодного звонка — cold-call-script

S.T. skill from the "Лиды и продажи" block (lead).

Генерирует скрипт холодного звонка под сегмент: структура разговора, вопросы, ветки от возражений и follow-up-касания.

## Features

- структура звонка: приветствие, выявление потребности, предложение, договорённость
- ветки ответов на типовые возражения по сегменту
- вопросы-квалификаторы
- тайминг этапов разговора
- шаблоны follow-up: письмо, сообщение, звонок через N дней

## Install

```bash
cp -r cold-call-script ~/.agents/skills/
python3 cold-call-script/scripts/cold_call_script.py --self-test
```

## Examples

```bash
python3 scripts/cold_call_script.py --segment b2b --out script.md
python3 scripts/cold_call_script.py --segment b2c --json
```

## License

MIT
