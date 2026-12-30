# Разбор логов

Разбирает текстовый лог: уровни ERROR/WARN/INFO, частые сообщения, таймлайн по часам и дням, фильтры по уровню и по тексту.

## Возможности

- извлечение времени и уровня из строки лога
- подсчёт строк по уровням, отдельно считаются ERROR и FATAL
- частые сообщения с нормализацией чисел и id
- таймлайн по часам или по дням
- фильтры: по уровню, по подстроке, только ошибки

## Установка

```bash
npm install -g @szhmi/log-parser-spru
log-parser-spru --help
```

Подробности — в [INSTALL.md](INSTALL.md).

## Использование

```bash
python3 scripts/log_parser.py --file app.log
```
```bash
python3 scripts/log_parser.py --file app.log --errors-only --top 10
```
```bash
python3 scripts/log_parser.py --file app.log --timeline day --json
```

Навык работает офлайн, только стандартная библиотека Python 3.12, без API-ключей и сети.

## Состав

- `SKILL.md` — описание навыка и сценарии применения;
- `SKILL.en.md` — английская версия;
- `scripts/log_parser.py` — рабочий скрипт;
- `examples/demo.md` — пример входа и выхода;
- `server.json` — манифест MCP.

## Код выхода

0 — успех; 1 — ошибка ввода; 2 — найдены проблемы.

## Лицензия

MIT, файл `LICENSE`.
