# Описание проекта — pr-description

S.T. skill from the "Разработка" block (dev).

Собирает описание проекта по шаблону: назначение, ключевые возможности, установка, использование, ограничения — и проверяет готовность к публикации.

## Features

- генерация Markdown-описания из JSON-данных
- проверка структуры: обязательные разделы на месте
- проверка длины описания и числа пунктов
- режим --scan по папке проекта: список файлов и команд
- финальный отчёт о готовности

## Install

```bash
cp -r pr-description ~/.agents/skills/
python3 pr-description/scripts/pr_description.py --self-test
```

## Examples

```bash
python3 scripts/pr_description.py --input meta.json --out DESCRIPTION.md
python3 scripts/pr_description.py --scan ./project --check DESCRIPTION.md
```

## License

MIT
