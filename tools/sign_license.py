#!/usr/bin/env python3
"""Выпуск ключей S.T. Engine — ручной инструмент для владельца пакета.

Генерирует и подписывает ключ для плана и срока. Закрытый ключ берётся из
файла, путь к которому задан переменной окружения ST_SKILLS_SIGNING_KEY
(файл лежит вне репозитория и не коммитится).

Примеры:
  python3 tools/sign_license.py --plan pro --days 365
  python3 tools/sign_license.py --plan lifetime
  python3 tools/sign_license.py --gen-key /path/to/secret.key
  python3 tools/sign_license.py --demo
  python3 tools/sign_license.py --self-test

Только стандартная библиотека Python 3.12. Сети нет.
"""
from __future__ import annotations

import argparse
import base64
import json
import os
import sys
from datetime import datetime, timezone
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))

import st_license as L  # noqa: E402


def parse_now(value: str | None) -> datetime | None:
    if not value:
        return None
    for fmt in ("%Y-%m-%d", "%Y-%m-%dT%H:%M:%S", "%Y-%m-%d %H:%M:%S"):
        try:
            return datetime.strptime(value, fmt)
        except ValueError:
            continue
    raise ValueError(f"bad --now value: {value}")


def cmd_gen_key(args: argparse.Namespace) -> int:
    path = Path(args.gen_key).expanduser()
    path.parent.mkdir(parents=True, exist_ok=True)
    seed = os.urandom(32)
    path.write_text(base64.b64encode(seed).decode("ascii") + "\n", encoding="ascii")
    try:
        os.chmod(path, 0o600)
    except Exception:
        pass
    public = L.ed25519_public_key(seed)
    print(f"Закрытый ключ: {path} (не коммитить, добавить в .gitignore)")
    print(f"Открытый ключ (base64): {base64.b64encode(public).decode('ascii')}")
    print(f"Открытый ключ (hex):    {public.hex()}")
    print()
    print("Положить открытый ключ в репозиторий:")
    print(f"  mkdir -p keys && cp <файл> keys/st_public.b64")
    print("  (или записать PEM-вариант в keys/st_public.pem)")
    return 0


def cmd_sign(args: argparse.Namespace) -> int:
    now = parse_now(args.now)
    days = None if args.days is None else int(args.days)
    try:
        seed = L.load_seed(args.key_file)
    except (FileNotFoundError, ValueError) as exc:
        print(f"Не удалось прочитать закрытый ключ: {exc}", file=sys.stderr)
        print("Укажите файл: ST_SKILLS_SIGNING_KEY=/путь/к/ключу", file=sys.stderr)
        return 2
    try:
        lic = L.make_license(args.plan, days=days, now=now, seed=seed,
                             skill=getattr(args, "skill", "") or "")
    except ValueError as exc:
        print(f"Ошибка: {exc}", file=sys.stderr)
        return 2
    if args.json:
        print(json.dumps(lic, ensure_ascii=False, indent=2))
        return 0
    print(f"Ключ: {lic['key']}")
    print(f"План: {lic['plan']}")
    print(f"Срок до: {lic['expires_at'] or 'бессрочно'}")
    print(f"Подпись: {lic['signature']}")
    print()
    print("Вставь в ~/.st-skills/license.json:")
    print(json.dumps(lic, ensure_ascii=False, indent=2))
    return 0


def cmd_demo(args: argparse.Namespace) -> int:
    seed = bytes(range(32))
    now = datetime(2026, 1, 1)
    print("Демо-выпуск ключей (тестовый seed, без сети):\n")
    for plan in ("free", "pro", "lifetime", "team"):
        lic = L.make_license(plan, now=now, seed=seed)
        check = L.verify_license(lic, now=now, public_key=L.ed25519_public_key(seed))
        status = "ok" if check["ok"] else check["reason"]
        print(f"  {plan:9} {lic['key']}  до {lic['expires_at'] or 'бессрочно':10}  проверка: {status}")
    print("\nТарифы (packs.json):")
    for tier in L.load_tiers().values():
        print(f"  {tier['id']:9} {tier['title']:26} {tier['price_rub']:>6} ₽  навыков: {len(tier['skills'])}")
    return 0


def _raises(fn) -> bool:
    try:
        fn()
        return False
    except Exception:
        return True


def cmd_self_test(args: argparse.Namespace) -> int:
    checks: list[tuple[str, bool]] = []

    def check(name: str, ok: bool) -> None:
        checks.append((name, bool(ok)))

    seed = bytes(range(32))
    pub = L.ed25519_public_key(seed)
    now = datetime(2026, 1, 1)

    check("Ed25519: публичный ключ 32 байта", len(pub) == 32)
    check("Ed25519: подпись 64 байта", len(L.ed25519_sign(seed, b"x")) == 64)
    check("Ed25519: подпись проверяется", L.ed25519_verify(pub, b"x", L.ed25519_sign(seed, b"x")))
    check("Ed25519: чужая подпись не проходит",
          not L.ed25519_verify(pub, b"x", L.ed25519_sign(bytes(range(1, 33)), b"x")))
    check("Ed25519: подменённое сообщение не проходит",
          not L.ed25519_verify(pub, b"y", L.ed25519_sign(seed, b"x")))
    broken = bytearray(L.ed25519_sign(seed, b"x"))
    broken[0] ^= 0x01
    check("Ed25519: битая подпись не проходит", not L.ed25519_verify(pub, b"x", bytes(broken)))

    key = L.encode_key(L.PLAN_CODES["pro"], 20000, 12345)
    parsed = L.decode_key(key)
    check("Ключ: формат ST-XXXX-XXXX-XXXX", key.startswith("ST-") and len(key.replace("ST-", "").replace("-", "")) == 12)
    check("Ключ: план распознан", parsed["ok"] and parsed["plan"] == "pro")
    check("Ключ: срок распознан", parsed["exp_day"] == 20000)
    check("Ключ: нет символов 0/1/I/O", not any(c in key for c in "01IO"))
    check("Ключ: мусор отклоняется", not L.decode_key("ST-XXXX-XXXX-XXXX")["ok"])
    check("Ключ: чужой префикс отклоняется", not L.decode_key("PC-AAAA-BBBB-CCCC")["ok"])
    check("Ключ: пустой отклоняется", not L.decode_key("")["ok"])

    lic = L.make_license("pro", days=365, now=now, seed=seed)
    good = L.verify_license(lic, now=now, public_key=pub)
    check("Лицензия: подпись сходится", good["ok"])
    check("Лицензия: план в порядке", good["plan"] == "pro")
    bad = dict(lic)
    bad["signature"] = base64.b64encode(b"\x00" * 64).decode("ascii")
    check("Лицензия: подделка не проходит", not L.verify_license(bad, now=now, public_key=pub)["ok"])
    wrong_plan = dict(lic)
    wrong_plan["plan"] = "lifetime"
    check("Лицензия: чужой план отклоняется",
          L.verify_license(wrong_plan, now=now, public_key=pub)["reason"] == "plan_mismatch")
    exp = L.make_license("pro", days=1, now=now, seed=seed)
    late = L.verify_license(exp, now=now + __import__("datetime").timedelta(days=3), public_key=pub)
    check("Лицензия: просроченная отклоняется", late["reason"] == "expired")

    lif = L.make_license("lifetime", now=now, seed=seed)
    check("Лицензия: бессрочная не истекает",
          L.verify_license(lif, now=now + __import__("datetime").timedelta(days=3650), public_key=pub)["ok"])

    free = L.load_free_skills()
    check("Тарифы: бесплатных навыков 5", len(free) == 5)
    check("Тарифы: free входит в tiers", "free" in L.load_tiers())
    check("Тарифы: цена pro 19900", L.tier_price("pro") == 19900)
    check("Тарифы: цена lifetime 39900", L.tier_price("lifetime") == 39900)
    check("Тарифы: цена team 4900", L.tier_price("team") == 4900)
    check("Тарифы: pro покрывает много навыков", len(L.plan_skills("pro")) > 50)

    allowed, status, plan = L.allowed_skills(lic, now=now, public_key=pub)
    check("Гейт: без ключа — только бесплатные", len(L.allowed_skills(None, now=now)[0]) == 5)
    check("Гейт: с ключом pro больше", len(allowed) > 5)
    check("Гейт: статус ok", status == "ok" and plan == "pro")
    check("Гейт: план free даёт только 5 навыков",
          len(L.allowed_skills(L.make_license("free", now=now, seed=seed), now=now, public_key=pub)[0]) == 5)
    check("Гейт: поддельная лицензия — только 5",
          len(L.allowed_skills(bad, now=now, public_key=pub)[0]) == 5)

    sing = L.make_license("single", now=now, seed=seed, skill="price-monitoring-tracker")
    sing_ok = L.verify_license(sing, now=now, public_key=pub)
    check("Single: ключ с префиксом SK-", sing["key"].startswith("SK-"))
    check("Single: подпись сходится", sing_ok["ok"] and sing_ok["plan"] == "single")
    check("Single: навык в payload", sing.get("skill") == "price-monitoring-tracker")
    check("Single: подмена навыка не проходит",
          L.verify_license(dict(sing, skill="video-studio"), now=now, public_key=pub)["reason"] == "bad_signature")
    check("Single: без навыка не выпускается",
          _raises(lambda: L.make_license("single", now=now, seed=seed, skill="")))
    check("Single: неизвестный навык не выпускается",
          _raises(lambda: L.make_license("single", now=now, seed=seed, skill="no-such-skill")))
    single_names, single_status, _ = L.allowed_skills(sing, now=now, public_key=pub)
    check("Single: гейт открывает навык и не больше",
          "price-monitoring-tracker" in single_names and "video-studio" not in single_names)
    check("Single: ST-префикс с кодом single отклоняется",
          L.decode_key(sing["key"].replace("SK-", "ST-"))["reason"] == "prefix_plan_mismatch")

    failed = [n for n, ok in checks if not ok]
    for name, ok in checks:
        print(f"  {'✓' if ok else '✗'} {name}")
    print(f"\nПроверок: {len(checks)}, провалено: {len(failed)}")
    return 0 if not failed else 1


def main(argv: list[str] | None = None) -> int:
    p = argparse.ArgumentParser(
        prog="sign_license.py",
        description="Выпуск ключей S.T. Engine (подпись Ed25519, всё локально).",
        epilog="Закрытый ключ берётся из ST_SKILLS_SIGNING_KEY (файл вне репозитория).",
    )
    p.add_argument("--plan", choices=sorted(L.PLAN_CODES),
                   help="тариф: free, pro, lifetime, team, single (490 ₽, один навык)")
    p.add_argument("--skill", default="", help="навык для тарифа single (например price-monitoring-tracker)")
    p.add_argument("--days", type=int, default=None, help="срок в днях; 0 — бессрочно")
    p.add_argument("--now", default=None, help="базовая дата (YYYY-MM-DD) вместо сегодняшней")
    p.add_argument("--key-file", default=None, help="файл закрытого ключа (по умолчанию ST_SKILLS_SIGNING_KEY)")
    p.add_argument("--gen-key", default=None, metavar="FILE", help="создать новый закрытый ключ в FILE")
    p.add_argument("--json", action="store_true", help="вывести только JSON лицензии")
    p.add_argument("--demo", action="store_true", help="показать пример выпуска без файлов")
    p.add_argument("--self-test", action="store_true", help="самопроверка инструмента")
    args = p.parse_args(argv)

    if args.self_test:
        return cmd_self_test(args)
    if args.demo:
        return cmd_demo(args)
    if args.gen_key:
        return cmd_gen_key(args)
    if not args.plan:
        p.error("нужен --plan (free, pro, lifetime, team, single)")
    if args.plan == "single" and not args.skill:
        p.error("для тарифа single нужен --skill <название навыка>")
    return cmd_sign(args)


if __name__ == "__main__":
    sys.exit(main())
