# Page Speed Checklist — чек-лист скорости

Проверяет готовую HTML-страницу по чек-листу скорости: размер HTML, число картинок и скриптов, ленивая загрузка, alt у картинок, размеры width и height, мета-описание, viewport, веб-шрифты и инлайн-стили. Выдаёт таблицу с итогом по каждому пункту. Используй перед публикацией лендинга. Работает офлайн.

## Возможности

- Проверяет размер HTML и количество ресурсов на странице
- Ищет картинки без loading=lazy, без alt и без width/height
- Проверяет наличие meta description и viewport
- Считает скрипты, CSS-файлы, веб-шрифты и инлайн-стили
- Разделяет критичные замечания и предупреждения, код выхода 2 при критичных

## Установка

Скопируйте папку навыка и запустите скрипт:

```bash
python3 scripts/page_speed_checklist.py --demo
```

Подробности — в `INSTALL.md`.

## Использование

```bash
python3 scripts/page_speed_checklist.py --file page.html
```
```bash
python3 scripts/page_speed_checklist.py --file page.html --out checklist.md
```
```bash
python3 scripts/page_speed_checklist.py --demo
```

## Код выхода

0 — критичных замечаний нет; 2 — есть критичные замечания; 1 — ошибка ввода

## Лицензия

MIT. Файл `LICENSE`.
