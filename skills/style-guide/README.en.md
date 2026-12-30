# Гайд по стилю — style-guide

S.T. skill from the "Контент и текст" block (content).

Собирает гайд по стилю бренда из правил в JSON/YAML-подобном виде и проверяет тексты на соответствие этому гайду.

## Features

- генерация style-guide.md по файлу правил
- проверка текста: стоп-слова, стоп-паттерны, длина абзаца и предложения
- проверка написания чисел: 100 или сто — по правилу
- отчёт с указанием мест нарушений
- режимы --check и --build

## Install

```bash
cp -r style-guide ~/.agents/skills/
python3 style-guide/scripts/style_guide.py --self-test
```

## Examples

```bash
python3 scripts/style_guide.py --build rules.json --out style-guide.md
python3 scripts/style_guide.py --check text.md --rules rules.json
```

## License

MIT
