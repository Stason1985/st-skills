# Описание проекта — pr-description

Навык S.T. из блока «Разработка» (dev).

Собирает описание проекта по шаблону: назначение, ключевые возможности, установка, использование, ограничения — и проверяет готовность к публикации.

## Возможности

- генерация Markdown-описания из JSON-данных
- проверка структуры: обязательные разделы на месте
- проверка длины описания и числа пунктов
- режим --scan по папке проекта: список файлов и команд
- финальный отчёт о готовности

## Установка

```bash
cp -r pr-description ~/.agents/skills/
python3 pr-description/scripts/pr_description.py --self-test
```

## Примеры

```bash
python3 scripts/pr_description.py --input meta.json --out DESCRIPTION.md
python3 scripts/pr_description.py --scan ./project --check DESCRIPTION.md
```

## Документы

- `SKILL.md` — описание навыка для агента
- `scripts/pr_description.py` — рабочий скрипт (Python 3.12, только стандартная библиотека)
- `examples/demo.md` — пример входа и выхода
- `INSTALL.md` — установка и запуск

## Лицензия

MIT
