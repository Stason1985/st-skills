# Unit Economics — unit economics

Computes unit economics of a deal from given inputs: price, cost, agent commission, marketing, tax, fixed monthly costs, term, CAC and LTV. Gives gross and net margin, profit after fixed costs, payback period and LTV/CAC. Use before a proposal and in negotiations. Works offline.

## Features

- Считает валовую прибыль, валовую и чистую маржу
- Учитывает комиссию агента, маркетинг и налог в процентах
- Считает постоянные расходы за горизонт и прибыль после них
- Считает срок окупаемости постоянных расходов и LTV/CAC
- Проверяет вводные и отказывается считать при отрицательных значениях

## Install

Copy the skill folder and run the script:

```bash
python3 scripts/unit_economics.py --demo
```

See `INSTALL.md` for details.

## Usage

```bash
python3 scripts/unit_economics.py --price 8900000 --cost 6500000 --commission 3 --months 12
```
```bash
python3 scripts/unit_economics.py --file model.json --out economics.md
```
```bash
python3 scripts/unit_economics.py --demo
```

## Exit codes

0 — успех; 2 — расчёт посчитан, но есть предупреждения по вводным; 1 — ошибка ввода

## License

MIT. See `LICENSE`.
