# Субтитры SRT

Проверяет и правит субтитры SRT: находит перекрытия, паузы, длинные и быстрые реплики, сдвигает таймкоды, разбивает текст и конвертирует в WebVTT.

## Возможности

- разбор SRT: номера, таймкоды, текст реплики
- проверка: пустые реплики, перекрытия, паузы, длина текста и скорость чтения
- сдвиг таймкодов на любое число секунд
- разбивка длинных реплик по словам с ограничением по длительности
- конвертация в WebVTT и выгрузка в файл

## Установка

```bash
npm install -g @szhmi/subtitle-srt-spru
subtitle-srt-spru --help
```

Подробности — в [INSTALL.md](INSTALL.md).

## Использование

```bash
python3 scripts/subtitle_srt.py --file subs.srt --check
```
```bash
python3 scripts/subtitle_srt.py --file subs.srt --shift 1.5 --out fixed.srt
```
```bash
python3 scripts/subtitle_srt.py --file subs.srt --to-vtt --out subs.vtt
```

Навык работает офлайн, только стандартная библиотека Python 3.12, без API-ключей и сети.

## Состав

- `SKILL.md` — описание навыка и сценарии применения;
- `SKILL.en.md` — английская версия;
- `scripts/subtitle_srt.py` — рабочий скрипт;
- `examples/demo.md` — пример входа и выхода;
- `server.json` — манифест MCP.

## Код выхода

0 — успех; 1 — ошибка ввода; 2 — найдены проблемы.

## Лицензия

MIT, файл `LICENSE`.
