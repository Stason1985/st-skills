# SemVer Check — version checking

Validates SemVer: parses a version string, compares versions, checks ranges like '>=1.2.0 <2.0.0', finds duplicates and invalid versions in a list, and computes the next bump (major, minor, patch). Use in release checks. Works offline.

## Features

- Разбирает версию на major, minor, patch и пре-релизную часть
- Сравнивает версии с корректным порядком (pre-release ниже релизной)
- Проверяет диапазоны с операторами >, >=, <, <=, =
- Находит дубли и некорректные версии в списке
- Считает следующий bump: major, minor, patch

## Install

Copy the skill folder and run the script:

```bash
python3 scripts/semver_check.py --demo
```

See `INSTALL.md` for details.

## Usage

```bash
python3 scripts/semver_check.py --check 1.2.3 2.0.0
```
```bash
python3 scripts/semver_check.py --file versions.txt --range ">=1.2.0 <2.0.0"
```
```bash
python3 scripts/semver_check.py --version 1.2.3 --bump minor
```

## Exit codes

0 — успех; 2 — найдены некорректные версии; 1 — ошибка ввода

## License

MIT. See `LICENSE`.
