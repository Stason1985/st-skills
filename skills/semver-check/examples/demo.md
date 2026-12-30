# Демо: SemVer Check — проверка версий

## Запуск

```bash
python3 scripts/semver_check.py --demo
```

Скрипт печатает демонстрационный разбор: обработанный вход, найденные
соответствия или замечания и итоговый результат. Сеть не используется.

## Пример данных

Пример входных данных и описание формата — в `SKILL.md`
и в разделе «Пример данных» этого файла.

## Реальный запуск

```bash
python3 scripts/semver_check.py --check 1.2.3 2.0.0
```
```bash
python3 scripts/semver_check.py --file versions.txt --range ">=1.2.0 <2.0.0"
```
```bash
python3 scripts/semver_check.py --version 1.2.3 --bump minor
```

## Код выхода

0 — успех; 2 — найдены некорректные версии; 1 — ошибка ввода
