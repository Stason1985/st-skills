#!/usr/bin/env python3
"""price-positioning — позиционирование по цене: ниши, конкурентные цены, рекомендация.

Использование:
    python3 price_positioning.py --input prices.json
    python3 price_positioning.py --input prices.csv --cost 90 --margin 25 --out price/
    python3 price_positioning.py --input prices.json --json
    python3 price_positioning.py --demo
    python3 price_positioning.py --self-test

Вход (JSON):
    {"our_price": 120, "cost": 95,
     "competitors": [{"name": "A", "price": 110, "volume": 300}, ...]}
Вход (CSV): name,price,volume

Что делает:
  1) Считает ценовые ниши (бюджетная, средняя, премиум) по квантилям рынка.
  2) Определяет, где стоит наша цена, ценовой индекс (медиана = 100) и дистанцию
     до ближайших конкурентов сверху и снизу.
  3) Рекомендует цену от себестоимости и целевой маржи; считает варианты со скидкой
     и эффект на маржу, выручку и отклонение от медианы.
  4) Отмечает ценовые дыры — интервалы без конкурентов.
Код выхода: 0 — успех, 1 — ошибка ввода.
"""
from __future__ import annotations

import argparse
import csv
import json
import sys
from pathlib import Path


def num(value, default=0.0):
    if value is None:
        return default
    if isinstance(value, (int, float)) and not isinstance(value, bool):
        return float(value)
    s = str(value).strip().replace(" ", "").replace(" ", "").replace(",", ".").replace("%", "")
    if not s:
        return default
    try:
        return float(s)
    except ValueError:
        return default


def fmt(value, digits=1):
    return f"{value:,.{digits}f}".replace(",", " ").replace(".", ",")


def r2(value):
    return round(value + 0.0, 2)


def quantile(sorted_vals, q):
    if not sorted_vals:
        return 0.0
    if len(sorted_vals) == 1:
        return sorted_vals[0]
    pos = q * (len(sorted_vals) - 1)
    lo = int(pos)
    hi = min(lo + 1, len(sorted_vals) - 1)
    frac = pos - lo
    return sorted_vals[lo] * (1 - frac) + sorted_vals[hi] * frac


def load(path):
    p = Path(path).expanduser()
    if not p.is_file():
        raise FileNotFoundError(f"Файл не найден: {p}")
    text = p.read_text(encoding="utf-8-sig")
    if p.suffix.lower() == ".json":
        try:
            data = json.loads(text)
        except json.JSONDecodeError as exc:
            raise ValueError(f"Файл не является JSON: {exc}") from exc
        if isinstance(data, list):
            data = {"competitors": data}
        rows = data.get("competitors") or data.get("rows") or []
        comps = []
        for r in rows:
            if isinstance(r, dict):
                comps.append({
                    "name": str(r.get("name") or "конкурент"),
                    "price": num(r.get("price")),
                    "volume": num(r.get("volume")),
                })
            elif isinstance(r, (int, float)):
                comps.append({"name": "конкурент", "price": num(r), "volume": 0.0})
        out = {
            "our_price": num(data.get("our_price")),
            "cost": num(data.get("cost")),
            "target_margin_pct": num(data.get("target_margin_pct"), 0.0),
            "competitors": comps,
        }
        return out
    delim = ";" if text.count(";") > text.count(",") else ","
    comps = []
    for row in csv.DictReader(text.splitlines(), delimiter=delim):
        if not row:
            continue
        clean = {(k or "").strip().lower(): v for k, v in row.items() if k}
        comps.append({
            "name": str(clean.get("name") or "конкурент"),
            "price": num(clean.get("price")),
            "volume": num(clean.get("volume")),
        })
    return {"our_price": 0.0, "cost": 0.0, "target_margin_pct": 0.0, "competitors": comps}


def classify(price, q1, q2, q3):
    if price <= q1:
        return "бюджетная"
    if price <= q2:
        return "средняя"
    if price <= q3:
        return "верхняя средняя"
    return "премиум"


def analyze(data, cost=None, margin=None):
    comps = [c for c in data["competitors"] if c["price"] > 0]
    our_price = num(data.get("our_price"))
    cost_val = num(data.get("cost")) if cost is None else cost
    margin_pct = num(data.get("target_margin_pct")) if margin is None else margin
    prices = sorted(c["price"] for c in comps)
    q1 = quantile(prices, 0.25)
    q2 = quantile(prices, 0.50)
    q3 = quantile(prices, 0.75)
    mean = sum(prices) / len(prices) if prices else 0.0
    rows = []
    for c in sorted(comps, key=lambda x: x["price"]):
        rows.append({
            "name": c["name"],
            "price": r2(c["price"]),
            "volume": r2(c["volume"]),
            "margin_pct": r2((c["price"] - cost_val) / c["price"] * 100.0) if c["price"] else 0.0,
            "vs_median_pct": r2((c["price"] - q2) / q2 * 100.0) if q2 else 0.0,
            "price_index": r2(c["price"] / q2 * 100.0) if q2 else 0.0,
            "niche": classify(c["price"], q1, q2, q3),
        })
    # Ценовые дыры
    gaps = []
    if prices:
        edges = [prices[0]] + [(prices[i] + prices[i + 1]) / 2 for i in range(len(prices) - 1)] + [prices[-1]]
        for i in range(len(prices) - 1):
            lo, hi = edges[i], edges[i + 1]
            if lo == hi:
                continue
            gaps.append({
                "from": r2(lo),
                "to": r2(hi),
                "width_pct": r2((hi - lo) / hi * 100.0) if hi else 0.0,
            })
    # Наша позиция
    below = [c for c in prices if c <= our_price]
    above = [c for c in prices if c > our_price]
    nearest_below = max(below) if below else None
    nearest_above = min(above) if above else None
    our_index = (our_price / q2 * 100.0) if q2 else 0.0
    our_margin = (our_price - cost_val) / our_price * 100.0 if our_price else 0.0
    # Рекомендация по цене
    rec_price = cost_val / (1 - margin_pct / 100.0) if margin_pct and margin_pct < 100 else our_price
    variants = []
    for disc in (0, 5, 10, 15, 20):
        price = rec_price * (1 - disc / 100.0)
        m = (price - cost_val) / price * 100.0 if price else 0.0
        variants.append({
            "discount_pct": disc,
            "price": r2(price),
            "margin_pct": r2(m),
            "profit_per_unit": r2(price - cost_val),
            "vs_median_pct": r2((price - q2) / q2 * 100.0) if q2 else 0.0,
            "niche": classify(price, q1, q2, q3),
        })
    # Плато цены: сколько объёма приходится на ценовые уровни
    levels = []
    for r in rows:
        levels.append({
            "price": r["price"],
            "volume": r["volume"],
            "revenue": r2(r["price"] * r["volume"]),
        })
    total_rev = sum(l["revenue"] for l in levels) or 1.0
    for l in levels:
        l["revenue_share_pct"] = r2(l["revenue"] / total_rev * 100.0)
    return {
        "n": len(rows),
        "min_price": r2(min(prices)) if prices else 0.0,
        "max_price": r2(max(prices)) if prices else 0.0,
        "median_price": r2(q2),
        "mean_price": r2(mean),
        "q1": r2(q1), "q3": r2(q3),
        "price_spread_pct": r2((max(prices) - min(prices)) / min(prices) * 100.0) if prices and min(prices) else 0.0,
        "competitors": rows,
        "gaps": gaps,
        "our_price": r2(our_price),
        "our_index": r2(our_index),
        "our_niche": classify(our_price, q1, q2, q3) if our_price else "не задана",
        "our_margin_pct": r2(our_margin),
        "nearest_below": r2(nearest_below) if nearest_below else None,
        "nearest_above": r2(nearest_above) if nearest_above else None,
        "cost": r2(cost_val),
        "target_margin_pct": r2(margin_pct),
        "recommended_price": r2(rec_price),
        "variants": variants,
        "levels": levels,
    }


def conclusions(res):
    out = []
    if not res["n"]:
        return ["Нет цен конкурентов — считать нечего."]
    out.append(
        f"Ценовой диапазон рынка: {fmt(res['min_price'])}–{fmt(res['max_price'])}, "
        f"медиана {fmt(res['median_price'])}, средняя {fmt(res['mean_price'])}, "
        f"разброс {fmt(res['price_spread_pct'])}%."
    )
    out.append(
        f"Ниши: бюджетная до {fmt(res['q1'])}, средняя {fmt(res['q1'])}–{fmt(res['median_price'])}, "
        f"верхняя средняя {fmt(res['median_price'])}–{fmt(res['q3'])}, премиум выше {fmt(res['q3'])}."
    )
    if res["our_price"]:
        out.append(
            f"Наша цена {fmt(res['our_price'])} — ниша «{res['our_niche']}», индекс "
            f"{fmt(res['our_index'])} (медиана = 100), маржа {fmt(res['our_margin_pct'])}%."
        )
        if res["nearest_below"] is not None and res["nearest_above"] is not None:
            out.append(
                f"Ближайшие конкуренты: снизу {fmt(res['nearest_below'])} "
                f"(разрыв {fmt(res['our_price'] - res['nearest_below'])}), "
                f"сверху {fmt(res['nearest_above'])} (разрыв {fmt(res['nearest_above'] - res['our_price'])})."
            )
        elif res["nearest_below"] is not None:
            out.append(f"Ближайший конкурент снизу: {fmt(res['nearest_below'])}.")
        else:
            out.append("Мы дешевле всех конкурентов на рынке.")
    if res["cost"] and res["target_margin_pct"]:
        out.append(
            f"Рекомендуемая цена при себестоимости {fmt(res['cost'])} и марже "
            f"{fmt(res['target_margin_pct'])}%: {fmt(res['recommended_price'])} "
            f"(это {fmt((res['recommended_price'] - res['median_price']) / res['median_price'] * 100.0)}% "
            f"к медиане рынка)."
        )
    wide = [g for g in res["gaps"] if g["width_pct"] > 15]
    if wide:
        g = max(wide, key=lambda x: x["width_pct"])
        out.append(f"Ценовая дыра: интервал {fmt(g['from'])}–{fmt(g['to'])} ({fmt(g['width_pct'])}%) без конкурентов.")
    return out


def tsv(rows, header):
    lines = ["\t".join(header)]
    for r in rows:
        lines.append("\t".join(str(r.get(h, "")) for h in header))
    return "\n".join(lines) + "\n"


def render(res):
    out = ["# Позиционирование по цене", ""]
    out.append("| Показатель | Значение |")
    out.append("|---|---|")
    for key in ("n", "min_price", "median_price", "mean_price", "max_price", "q1", "q3",
                "price_spread_pct", "our_price", "our_index", "our_niche", "our_margin_pct",
                "cost", "target_margin_pct", "recommended_price"):
        out.append(f"| {key} | {res[key]} |")
    out.append("")
    out.append("## Конкурентные цены")
    out.append("")
    out.append("| Конкурент | Цена | Объём | Маржа % | К медиане % | Индекс | Ниша |")
    out.append("|---|---|---|---|---|---|---|")
    for r in res["competitors"]:
        out.append(f"| {r['name']} | {fmt(r['price'])} | {fmt(r['volume'])} | {fmt(r['margin_pct'])} | "
                   f"{fmt(r['vs_median_pct'])} | {fmt(r['price_index'])} | {r['niche']} |")
    out.append("")
    out.append("## Варианты цены и скидки")
    out.append("")
    out.append("| Скидка % | Цена | Маржа % | Прибыль с единицы | К медиане % | Ниша |")
    out.append("|---|---|---|---|---|---|")
    for v in res["variants"]:
        out.append(f"| {v['discount_pct']} | {fmt(v['price'])} | {fmt(v['margin_pct'])} | "
                   f"{fmt(v['profit_per_unit'])} | {fmt(v['vs_median_pct'])} | {v['niche']} |")
    out.append("")
    out.append("## Выводы")
    out.append("")
    for c in conclusions(res):
        out.append(f"- {c}")
    out.append("")
    return "\n".join(out)


def write_out(out_dir, res):
    d = Path(out_dir).expanduser()
    d.mkdir(parents=True, exist_ok=True)
    files = {
        "prices.tsv": tsv(res["competitors"], ["name", "price", "volume", "margin_pct", "vs_median_pct", "price_index", "niche"]),
        "variants.tsv": tsv(res["variants"], ["discount_pct", "price", "margin_pct", "profit_per_unit", "vs_median_pct", "niche"]),
        "gaps.tsv": tsv(res["gaps"], ["from", "to", "width_pct"]),
        "levels.tsv": tsv(res["levels"], ["price", "volume", "revenue", "revenue_share_pct"]),
        "report.md": render(res),
    }
    for name, content in files.items():
        (d / name).write_text(content, encoding="utf-8")
    return d, list(files)


def demo_data():
    return {
        "our_price": 128, "cost": 96, "target_margin_pct": 25,
        "competitors": [
            {"name": "Альфа", "price": 99, "volume": 420},
            {"name": "Бета", "price": 115, "volume": 300},
            {"name": "Гамма", "price": 132, "volume": 260},
            {"name": "Дельта", "price": 165, "volume": 140},
        ],
    }


def _self_test():
    checks = []

    def check(name, cond):
        checks.append((name, bool(cond)))

    check("квантиль середина", abs(quantile([1, 2, 3, 4], 0.5) - 2.5) < 1e-9)
    check("квантиль края", abs(quantile([1, 2, 3, 4], 0.0) - 1.0) < 1e-9)
    check("квантиль одного элемента", quantile([7], 0.9) == 7)
    check("классификация ниш", classify(10, 20, 40, 60) == "бюджетная")
    check("классификация премиума", classify(100, 20, 40, 60) == "премиум")

    res = analyze(demo_data())
    check("конкурентов 4", res["n"] == 4)
    check("медиана 123.5", abs(res["median_price"] - 123.5) < 0.1)
    check("минимум 99", abs(res["min_price"] - 99) < 0.1)
    check("рекомендованная цена > себестоимости", res["recommended_price"] > res["cost"])
    check("маржа рекомендации близка к цели", abs(res["variants"][0]["margin_pct"] - 25.0) < 0.5)
    check("вариантов скидки 5", len(res["variants"]) == 5)
    check("скидка снижает цену", res["variants"][-1]["price"] < res["variants"][0]["price"])
    check("дыры посчитаны", len(res["gaps"]) == 3)
    check("выводы есть", len(conclusions(res)) >= 4)
    check("tsv с заголовком", "price_index" in tsv(res["competitors"], ["name", "price", "volume", "margin_pct", "vs_median_pct", "price_index", "niche"]))
    check("пустой рынок не падает", analyze({"competitors": []})["n"] == 0)
    check("выводы для пустого рынка", conclusions(analyze({"competitors": []})) != [])

    ok = all(c[1] for c in checks)
    for name, r in checks:
        if not r:
            print(f"FAIL: {name}")
    print(f"PASS {sum(1 for c in checks if c[1])}/{len(checks)}")
    return 0 if ok else 1


def main(argv=None):
    ap = argparse.ArgumentParser(description="price-positioning — ценовые ниши и рекомендация по цене")
    ap.add_argument("--input", "-i", help="JSON или CSV с ценами конкурентов")
    ap.add_argument("--cost", type=float, help="себестоимость единицы")
    ap.add_argument("--margin", type=float, help="целевая маржа в процентах")
    ap.add_argument("--out", "-o", help="папка для TSV-таблиц и отчёта")
    ap.add_argument("--json", action="store_true", help="вывести результат в JSON")
    ap.add_argument("--demo", action="store_true", help="демонстрационный прогон")
    ap.add_argument("--self-test", action="store_true", help="самопроверка")
    args = ap.parse_args(argv)

    if args.self_test:
        return _self_test()
    if args.demo:
        data = demo_data()
    else:
        if not args.input:
            ap.print_help()
            return 1
        try:
            data = load(args.input)
        except (FileNotFoundError, ValueError) as exc:
            print(str(exc), file=sys.stderr)
            return 1
    res = analyze(data, cost=args.cost, margin=args.margin)
    if args.json:
        print(json.dumps(res, ensure_ascii=False, indent=2, default=str))
    else:
        print(render(res))
    if args.out:
        dpath, files = write_out(args.out, res)
        print(f"\nФайлы записаны в {dpath}: " + ", ".join(sorted(files)))
    return 0


if __name__ == "__main__":
    sys.exit(main())
