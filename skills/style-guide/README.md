# Гайд по стилю — style-guide

Навык S.T. из блока «Контент и текст» (content).

Собирает гайд по стилю бренда из правил в JSON/YAML-подобном виде и проверяет тексты на соответствие этому гайду.

## Возможности

- генерация style-guide.md по файлу правил
- проверка текста: стоп-слова, стоп-паттерны, длина абзаца и предложения
- проверка написания чисел: 100 или сто — по правилу
- отчёт с указанием мест нарушений
- режимы --check и --build

## Установка

```bash
cp -r style-guide ~/.agents/skills/
python3 style-guide/scripts/style_guide.py --self-test
```

## Примеры

```bash
python3 scripts/style_guide.py --build rules.json --out style-guide.md
python3 scripts/style_guide.py --check text.md --rules rules.json
```

## Документы

- `SKILL.md` — описание навыка для агента
- `scripts/style_guide.py` — рабочий скрипт (Python 3.12, только стандартная библиотека)
- `examples/demo.md` — пример входа и выхода
- `INSTALL.md` — установка и запуск

## Лицензия

MIT
