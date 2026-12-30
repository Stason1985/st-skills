# Redirect Map — redirect map

Builds and validates a redirect map: finds duplicate sources, loops, long chains, self-redirects and unsupported status codes, and produces .htaccess rules plus a rule table. Use when moving pages or restructuring a site. Works offline.

## Features

- Проверяет дубли источников и пустые адреса
- Находит циклы и строит цепочки редиректов
- Проверяет код ответа: 301, 302, 307, 308
- Отмечает редирект на самого себя
- Генерирует файл .htaccess с правилами Redirect

## Install

Copy the skill folder and run the script:

```bash
python3 scripts/redirect_map.py --demo
```

See `INSTALL.md` for details.

## Usage

```bash
python3 scripts/redirect_map.py --file redirects.json --base https://example.ru
```
```bash
python3 scripts/redirect_map.py --file redirects.json --out redirects.htaccess
```
```bash
python3 scripts/redirect_map.py --demo
```

## Exit codes

0 — ошибок нет; 2 — в правилах есть ошибки; 1 — ошибка ввода

## License

MIT. See `LICENSE`.
