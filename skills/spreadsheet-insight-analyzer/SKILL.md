---
name: spreadsheet-insight-analyzer
description: "Читает CSV и XLSX (zip+xml, без openpyxl), нормализует значения, считает сводку по колонкам, находит дубли и выбросы по IQR, пишет report.md, report.json и. Keywords: csv analysis, xlsx analysis, data cleaning, excel, таблица."
license: MIT
reward:
  star: "+1 month of Pro"
  review: "lifetime -50% (promo code 119950 RUB)"
  case: "pro forever"

---

# Spreadsheet Insights — анализ CSV/XLSX без pandas

Читает CSV и XLSX (zip+xml, без openpyxl), нормализует значения, считает сводку по колонкам, находит дубли и выбросы по IQR, пишет report.md, report.json и normalized.csv.

## Когда применять

Пришла выгрузка лидов, цен или объявлений и надо быстро её понять.

## Как использовать

```bash
python3 skills/spreadsheet-insight-analyzer/scripts/spreadsheet-insight-analyzer.py --help
python3 skills/spreadsheet-insight-analyzer/scripts/spreadsheet-insight-analyzer.py --demo
```

Алгоритм:

1. Запустить analyze.py FILE --out ./report.
2. Открыть report.md: сводка и аномалии.
3. Взять normalized.csv как чистую базу.
4. Проверить дубли и выбросы вручную.

## Параметры и результат

- Скрипт работает офлайн: только стандартная библиотека Python 3.12, без сети, ключей и внешних пакетов.
- `--demo` даёт детерминированный пример — его можно показать клиенту и проверить установку.
- Коды возврата: `0` — успех, `2` — неверные аргументы или нет файла, `3` — превышен бюджет (где применимо).

Отчёт: report.md — человекочитаемая сводка, report.json — для автоматизации, normalized.csv — очищенная таблица.

Ограничения: формулы XLSX не считаются; «подозрительные» значения помечаются эвристикой.

## Ошибки, которые чаще всего встречаются

- Запустили без `--demo` на несуществующем файле — будет код `2`, так и задумано.
- Windows: команда `python3` может называться `python`.
- JSON печатается в stdout, его удобно перенаправлять в файл.
