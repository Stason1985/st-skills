#!/usr/bin/env python3
"""Квалификация лидов: скоринг по бюджету, сроку, площади и потребности + шаблоны ответа.

Использование:
    python3 score_lead.py FILE [--json] [--demo]
    python3 score_lead.py --lead '{"name":"Иван","budget":9000000,"deadline_months":3,"area":58,"need":"квартира"}'

Файл: JSON (список объектов) или CSV с колонками.
Ключи и интернет не нужны. Телефоны в открытом виде не выводятся — только маска.
"""
from __future__ import annotations
import sys as _sys
if "--self-test" in _sys.argv:
    import os as _os
    _sys.path.insert(0, _os.path.dirname(_os.path.abspath(__file__)))
    from _selftest import run_self_test
    raise SystemExit(run_self_test(__file__))

import argparse
import csv
import json
import re
import sys
from pathlib import Path

DEMO_LEADS = [
    {"name": "Иван", "budget": 9000000, "deadline_months": 3, "area": 58,
     "need": "новостройка", "phone": "+7 900 123-45-67", "source": "avito"},
    {"name": "Мария", "budget": 4200000, "deadline_months": 9, "area": 34,
     "need": "вторичка", "phone": "+7 901 234-56-78", "source": "telegram"},
    {"name": "Пётр", "budget": 7000000, "deadline_months": 2, "area": 71,
     "need": "новостройка", "phone": "89991234567", "source": "instagram"},
]

OBJECTION_TEXTS = {
    "дорого": "Понимаю. Давайте посмотрим варианты с меньшей площадью в том же районе — "
              "это обычно даёт нужную экономию без потери новостройки.",
    "позже": "Хорошо, зафиксирую. Когда планируете вернуться к вопросу? Поставлю напоминание "
             "и пришлю подборку, чтобы смотреть без спешки.",
    "думаю": "Хорошо. Что именно смущает — цена, срок сдачи или планировка? "
             "Отвечу по конкретному пункту.",
    "ипотека": "Посчитаю платёж под ваш бюджет и первоначальный взнос. Есть ли ограничение "
               "по первоначальному взносу, который мы должны уложить?",
}

CALL_SCRIPT = (
    "1. Приветствие и цель звонка (15 сек).\n"
    "2. Уточнение потребности: что ищете, в каком районе, какой бюджет.\n"
    "3. Квалификация: срок покупки, потребность в ипотеке, площадь.\n"
    "4. Предложение: 2–3 варианта под эти критерии и одна альтернатива по бюджету.\n"
    "5. Фиксация договорённости: что пришлём и когда перезвоним.\n"
)


def mask_phone(phone: str) -> str:
    digits = re.sub(r"\D", "", str(phone or ""))
    if len(digits) < 7:
        return "скрыт"
    return "+7 ***%s-%s-%s" % (digits[-7:-4], digits[-4:-2], digits[-2:])


def score_lead(lead: dict) -> dict:
    budget = float(lead.get("budget") or 0)
    months = float(lead.get("deadline_months") or 0)
    area = float(lead.get("area") or 0)
    need = str(lead.get("need") or "").lower()

    budget_score = 0
    if budget >= 8000000:
        budget_score = 30
    elif budget >= 5000000:
        budget_score = 22
    elif budget >= 3000000:
        budget_score = 14
    elif budget > 0:
        budget_score = 6

    time_score = 0
    if 0 < months <= 1:
        time_score = 25
    elif months <= 3:
        time_score = 20
    elif months <= 6:
        time_score = 12
    elif months <= 12:
        time_score = 6
    elif months > 0:
        time_score = 2

    area_score = 0
    if area >= 60:
        area_score = 15
    elif area >= 40:
        area_score = 11
    elif area > 0:
        area_score = 6

    need_score = 15 if "новострой" in need else (8 if need else 3)

    total = budget_score + time_score + area_score + need_score
    if total >= 70:
        tier, priority = "A", "hot"
    elif total >= 45:
        tier, priority = "B", "warm"
    else:
        tier, priority = "C", "cold"

    if not budget:
        question = "Какой у вас бюджет на покупку и рассматриваете ли ипотеку?"
    elif months > 12 or months == 0:
        question = "Когда планируете покупку? Какой горизонт вам подходит?"
    elif area == 0:
        question = "Какая площадь вам нужна и сколько комнат?"
    else:
        question = "Есть ли пожелания по району или сроку сдачи дома?"

    return {
        "имя": lead.get("name") or "Клиент",
        "телефон": mask_phone(lead.get("phone", "")),
        "бюджет": budget,
        "срок_месяцев": months,
        "площадь": area,
        "потребность": need or "не указана",
        "источник": lead.get("source") or "unknown",
        "баллы": {"бюджет": budget_score, "срок": time_score, "площадь": area_score,
                  "потребность": need_score},
        "балл_итого": total,
        "класс": tier,
        "приоритет": priority,
        "следующий_вопрос": question,
    }


def reply_template(scored: dict) -> str:
    return (
        "Здравствуйте! Подобрал варианты под ваш запрос: {need}, бюджет до {budget:,.0f} ₽, "
        "ориентир по сроку — {months} мес.\n"
        "Чтобы не тратить ваше время, уточните один момент: {q}\n"
        "Пришлю 2–3 варианта с ценами и сроками сдачи — сможете посмотреть сегодня?"
    ).format(
        need=scored["потребность"],
        budget=scored["бюджет"],
        months=scored["срок_месяцев"],
        q=scored["следующий_вопрос"],
    )


def load_leads(path: Path):
    if path.suffix.lower() == ".csv":
        with open(path, encoding="utf-8-sig", newline="") as f:
            return list(csv.DictReader(f))
    data = json.loads(path.read_text(encoding="utf-8"))
    if isinstance(data, dict):
        data = data.get("leads") or [data]
    return list(data)


def main(argv=None) -> int:
    ap = argparse.ArgumentParser(description="Квалификация лидов")
    ap.add_argument("file", nargs="?", help="JSON или CSV с лидами")
    ap.add_argument("--lead", default="", help="один лид в виде JSON")
    ap.add_argument("--json", action="store_true", help="вывести только JSON")
    ap.add_argument("--demo", action="store_true", help="оффлайн-пример")
    args = ap.parse_args(argv)

    if args.lead:
        leads = [json.loads(args.lead)]
    elif args.demo or not args.file:
        leads = DEMO_LEADS
    else:
        p = Path(args.file).expanduser()
        if not p.exists():
            print("Файл не найден: %s" % p, file=sys.stderr)
            return 2
        leads = load_leads(p)

    scored = [score_lead(l) for l in leads]
    scored.sort(key=lambda s: s["балл_итого"], reverse=True)

    if args.json:
        print(json.dumps(scored, ensure_ascii=False, indent=2))
        return 0

    for s in scored:
        print("[%s] %s — %d баллов (бюджет %d / срок %d / площадь %d / потребность %d), "
              "тел. %s, источник %s"
              % (s["класс"], s["имя"], s["балл_итого"], s["баллы"]["бюджет"], s["баллы"]["срок"],
                 s["баллы"]["площадь"], s["баллы"]["потребность"], s["телефон"], s["источник"]))
        print("   Вопрос: %s" % s["следующий_вопрос"])
    print("\n--- Шаблон ответа (класс A) ---")
    if scored:
        print(reply_template(scored[0]))
    print("\n--- Ответы на возражения ---")
    for k, v in OBJECTION_TEXTS.items():
        print("* %s: %s" % (k, v))
    print("\n--- Скрипт звонка ---\n" + CALL_SCRIPT)
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
