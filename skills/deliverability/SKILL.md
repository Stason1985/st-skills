---
name: deliverability
description: "Офлайн-аудит почтовой доставляемости: разбор SPF/DKIM/DMARC, оценка риска баунса, план исправлений. Keywords: email, spf, dkim, dmarc, bounce, доставляемость. Keywords: email, spf, dkim, dmarc, bounce."
license: MIT
reward:
  star: "+1 month of Pro"
  review: "lifetime -50% (promo code 119950 RUB)"
  case: "pro forever"

---

# Deliverability — SPF, DKIM, DMARC и риск баунса

## Что делает

Читает DNS-ответы или конфиг (текстом) и разбирает SPF, DKIM и DMARC: механизмы, число
DNS-запросов, `+all` вместо `-all`, длину ключа, политику `p=`, `adkim`/`aspf`, `pct`.
Отдельно считает риск баунса: объём базы, hard/soft-баунс, наличие `list-unsubscribe`, PTR и
отслеживания вовлечённости. На выходе — оценка 0–100 и упорядоченный план исправлений.

Коды возврата: `0` — критичных проблем нет, `1` — есть критичные (нет SPF или DMARC).

## Запуск

```bash
python3 skills/deliverability/scripts/deliverability.py --records dig.txt --mailboxes 12000 --hard-bounce 4.2
python3 skills/deliverability/scripts/deliverability.py --records-text "v=spf1 ... ~all" --json
python3 skills/deliverability/scripts/deliverability.py --demo
```

## Демо

Разбирает тестовые записи SPF/DMARC/DKIM и считает риск баунса: 43/100, высокий риск, план из шести пунктов.

## Примечания

Код и тексты этого скилла оригинальны, написаны с нуля; лицензия MIT. Скилл полностью офлайн: только стандартная библиотека, без ключей и сетевых вызовов.
