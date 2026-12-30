# subtitle-srt — пример

## Демо без своих файлов

```bash
python3 scripts/subtitle_srt.py --demo
```

Скрипт печатает детерминированный пример и завершается с кодом 0.

## Работа на своих данных

```bash
python3 scripts/subtitle_srt.py --file subs.srt --check
```
```bash
python3 scripts/subtitle_srt.py --file subs.srt --shift 1.5 --out fixed.srt
```
```bash
python3 scripts/subtitle_srt.py --file subs.srt --to-vtt --out subs.vtt
```

## Самопроверка

```bash
python3 scripts/subtitle_srt.py --self-test
```

Ожидаемый вывод: строка `PASS N/N` и код выхода 0.

Скрипт работает офлайн, только со стандартной библиотекой Python 3.12.
