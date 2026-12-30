---
name: secrets-scan
description: Searches files for exposed keys, tokens, passwords and connection strings: private keys, cloud keys, JWTs, passwords in code, connection strings, generic secrets. Shows masked matches with severity. Use before committing or publishing. Works offline.
license: MIT
---

# Secrets Scan — secret detection

## When to use

- проверить репозиторий перед коммитом;
- найти пароли в коде и конфигах;
- подготовить отчёт по утечкам секретов;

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

## What it does

- Девять типов правил: приватные ключи, ключи облаков, токены, JWT, пароли, строки подключения
- Показывает совпадения в замаскированном виде, секрет не печатается целиком
- Присваивает уровень критичности каждой находке
- Пропускает служебные папки и бинарные файлы
- Пишет JSON-отчёт и возвращает код выхода 2 при критичных находках

## Exit codes

0 — критичных находок нет; 2 — найдены критичные находки; 1 — ошибка ввода

## Limitations

- Только стандартная библиотека Python 3.12
- Работает офлайн, без сети и API-ключей
- Эвристики могут давать ложные срабатывания и пропускать неизвестные форматы
