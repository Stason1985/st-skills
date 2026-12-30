# Черновик OKR — okr-draft

S.T. skill from the "Операционка" block (ops).

Собирает черновик OKR из целей и ключевых результатов, оценивает измеримость формулировок, считает средний уровень уверенности и делает сводку.

## Features

- структура: цель, ключевые результаты, метрика, значение, уверенность
- проверка измеримости: есть ли метрика, число, срок
- поиск размытых глаголов без числа
- средний уровень уверенности по цели и по периоду
- экспорт в Markdown и JSON

## Install

```bash
cp -r okr-draft ~/.agents/skills/
python3 okr-draft/scripts/okr_draft.py --self-test
```

## Examples

```bash
python3 scripts/okr_draft.py --input okr.json --out okr.md
python3 scripts/okr_draft.py --input okr.json --json
```

## License

MIT
