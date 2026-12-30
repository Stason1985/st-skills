# Secrets Scan — secret detection

Searches files for exposed keys, tokens, passwords and connection strings: private keys, cloud keys, JWTs, passwords in code, connection strings, generic secrets. Shows masked matches with severity. Use before committing or publishing. Works offline.

## Features

- Девять типов правил: приватные ключи, ключи облаков, токены, JWT, пароли, строки подключения
- Показывает совпадения в замаскированном виде, секрет не печатается целиком
- Присваивает уровень критичности каждой находке
- Пропускает служебные папки и бинарные файлы
- Пишет JSON-отчёт и возвращает код выхода 2 при критичных находках

## Install

Copy the skill folder and run the script:

```bash
python3 scripts/secrets_scan.py --demo
```

See `INSTALL.md` for details.

## Usage

```bash
python3 scripts/secrets_scan.py --dir ./src
```
```bash
python3 scripts/secrets_scan.py --dir . --ext .env .py --json
```
```bash
python3 scripts/secrets_scan.py --demo
```

## Exit codes

0 — критичных находок нет; 2 — найдены критичные находки; 1 — ошибка ввода

## License

MIT. See `LICENSE`.
