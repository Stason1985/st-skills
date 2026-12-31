#!/usr/bin/env python3
"""Лицензия S.T. Engine: формат ключа, подпись Ed25519, проверка — всё офлайн.

Ключ: ST-XXXX-XXXX-XXXX (12 символов base32 без 0/1/I/O, 60 бит полезной
нагрузки). Внутри ключа зашиты план тарифа, срок действия и случайная часть.

  биты 57..59 — код плана (3 бита): 1 free, 2 pro, 3 lifetime, 4 team
  биты 42..56 — день окончания срока (15 бит, дни от 2020-01-01; 0 = бессрочно)
  биты  0..41 — случайная часть (42 бита)

Подпись: Ed25519 (RFC 8032) над каноническим сообщением
  b"ST-SKILLS-1|<ключ>|<код плана>|<день окончания>"
Открытый ключ лежит в репозитории (keys/st_public.pem) — он не секрет.
Закрытый ключ хранится вне репозитория, путь задаётся переменной окружения
ST_SKILLS_SIGNING_KEY.

Только стандартная библиотека Python 3.12. Сети нет.
"""
from __future__ import annotations

import base64
import hashlib
import json
import os
from datetime import date, datetime, timedelta, timezone
from pathlib import Path

ALPHABET = "ABCDEFGHJKLMNPQRSTUVWXYZ23456789"
KEY_PREFIX = "ST-"
SINGLE_KEY_PREFIX = "SK-"
EPOCH_2020 = date(2020, 1, 1)

# Коды планов. Списки навыков по планам берутся из packs.json (pricing.tiers).
PLAN_CODES = {"free": 1, "pro": 2, "lifetime": 3, "team": 4, "single": 5}
CODE_PLANS = {v: k for k, v in PLAN_CODES.items()}

# Стандартные дни по умолчанию для планов (срок в ключе задаётся --days).
PLAN_DEFAULT_DAYS = {"free": 0, "pro": 365, "lifetime": 0, "team": 30, "single": 0}
# План «single» — разовый тариф на один навык (490 ₽). Навык зашит в подпись,
# поэтому подменить его в payload нельзя.
SINGLE_PLAN_CODE = 5

LICENSE_VERSION = 1
SIGN_MESSAGE_PREFIX = "ST-SKILLS-1"
REPO_ROOT = Path(__file__).resolve().parent.parent
PUBLIC_KEY_PEM = REPO_ROOT / "keys" / "st_public.pem"
PUBLIC_KEY_B64 = REPO_ROOT / "keys" / "st_public.b64"
PACKS_JSON = REPO_ROOT / "packs.json"
SKILLS_JSON = REPO_ROOT / "skills.json"

# --- Ed25519 (RFC 8032), реализация на стандартной библиотеке ---------------
_P = 2 ** 255 - 19
_L = 2 ** 252 + 27742317777372353535851937790883648493
_D = -121665 * pow(121666, _P - 2, _P) % _P
_SQRT_M1 = pow(2, (_P - 1) // 4, _P)


def _sha512(data: bytes) -> bytes:
    return hashlib.sha512(data).digest()


def _recover_x(y: int, sign: int):
    if y >= _P:
        return None
    x2 = (y * y - 1) * pow(_D * y * y + 1, _P - 2, _P) % _P
    if x2 == 0:
        return 0 if sign == 0 else None
    x = pow(x2, (_P + 3) // 8, _P)
    if (x * x - x2) % _P != 0:
        x = x * _SQRT_M1 % _P
    if (x * x - x2) % _P != 0:
        return None
    if (x & 1) != sign:
        x = _P - x
    return x


def _point_add(p, q):
    a = (p[1] - p[0]) * (q[1] - q[0]) % _P
    b = (p[1] + p[0]) * (q[1] + q[0]) % _P
    c = 2 * p[3] * q[3] * _D % _P
    d = 2 * p[2] * q[2] % _P
    e, f, g, h = b - a, d - c, d + c, b + a
    return (e * f % _P, g * h % _P, f * g % _P, e * h % _P)


def _point_mul(scalar: int, point):
    result = (0, 1, 1, 0)
    while scalar > 0:
        if scalar & 1:
            result = _point_add(result, point)
        point = _point_add(point, point)
        scalar >>= 1
    return result


_GY = 4 * pow(5, _P - 2, _P) % _P
_GX = _recover_x(_GY, 0)
_G = (_GX, _GY, 1, _GX * _GY % _P)


def _point_compress(point) -> bytes:
    zinv = pow(point[2], _P - 2, _P)
    x = point[0] * zinv % _P
    y = point[1] * zinv % _P
    return int.to_bytes(y | ((x & 1) << 255), 32, "little")


def _point_decompress(data: bytes):
    if len(data) != 32:
        return None
    value = int.from_bytes(data, "little")
    sign = value >> 255
    y = value & ((1 << 255) - 1)
    x = _recover_x(y, sign)
    if x is None:
        return None
    return (x, y, 1, x * y % _P)


def _point_equal(p, q) -> bool:
    if p is None or q is None:
        return False
    return (p[0] * q[2] - q[0] * p[2]) % _P == 0 and (p[1] * q[2] - q[1] * p[2]) % _P == 0


def _secret_expand(seed: bytes):
    h = _sha512(seed)
    a = int.from_bytes(h[:32], "little")
    a &= (1 << 254) - 8
    a |= 1 << 254
    return a, h[32:]


def ed25519_public_key(seed: bytes) -> bytes:
    """Открытый ключ (32 байта) из закрытого seed (32 байта)."""
    if len(seed) != 32:
        raise ValueError("seed must be 32 bytes")
    a, _ = _secret_expand(seed)
    return _point_compress(_point_mul(a, _G))


def ed25519_sign(seed: bytes, message: bytes) -> bytes:
    """Детерминированная подпись Ed25519 (64 байта)."""
    if len(seed) != 32:
        raise ValueError("seed must be 32 bytes")
    a, prefix = _secret_expand(seed)
    r = int.from_bytes(_sha512(prefix + message), "little") % _L
    point_r = _point_mul(r, _G)
    enc_r = _point_compress(point_r)
    h = int.from_bytes(_sha512(enc_r + ed25519_public_key(seed) + message), "little") % _L
    s = (r + h * a) % _L
    return enc_r + int.to_bytes(s, 32, "little")


def ed25519_verify(public_key: bytes, message: bytes, signature: bytes) -> bool:
    """Проверка подписи Ed25519. Возвращает True/False, исключений не бросает."""
    if len(public_key) != 32 or len(signature) != 64:
        return False
    point_r = _point_decompress(signature[:32])
    point_a = _point_decompress(public_key)
    if point_r is None or point_a is None:
        return False
    s = int.from_bytes(signature[32:], "little")
    if s >= _L:
        return False
    h = int.from_bytes(_sha512(signature[:32] + public_key + message), "little") % _L
    left = _point_mul(s, _G)
    right = _point_add(point_r, _point_mul(h, point_a))
    return _point_equal(left, right)


# --- формат ключа -----------------------------------------------------------
def encode_key(plan_code: int, exp_day: int, nonce: int) -> str:
    """Собрать ключ из кода плана, дня срока и случайной части.

    Префикс зависит от плана: ST- для free/pro/lifetime/team, SK- для single.
    """
    if not 1 <= plan_code <= 7:
        raise ValueError("bad plan code")
    if not 0 <= exp_day < (1 << 15):
        raise ValueError("bad expiry day")
    if not 0 <= nonce < (1 << 42):
        raise ValueError("bad nonce")
    payload = (plan_code << 57) | (exp_day << 42) | nonce
    chars = [ALPHABET[(payload >> (5 * (11 - i))) & 31] for i in range(12)]
    body = "".join(chars)
    prefix = SINGLE_KEY_PREFIX if plan_code == SINGLE_PLAN_CODE else KEY_PREFIX
    return f"{prefix}{body[0:4]}-{body[4:8]}-{body[8:12]}"


def decode_key(key: str) -> dict:
    """Разобрать ключ. Возвращает dict: ok, plan, plan_code, exp_day, expires_at, nonce, reason."""
    out = {"ok": False, "key": "", "plan": "", "plan_code": 0, "exp_day": 0,
           "expires_at": "", "nonce": 0, "prefix": "", "reason": ""}
    k = (key or "").strip().upper()
    if not k:
        out["reason"] = "empty"
        return out
    if k.startswith(SINGLE_KEY_PREFIX):
        prefix, body = SINGLE_KEY_PREFIX, k[len(SINGLE_KEY_PREFIX):].replace("-", "")
    elif k.startswith(KEY_PREFIX):
        prefix, body = KEY_PREFIX, k[len(KEY_PREFIX):].replace("-", "")
    else:
        out["reason"] = "bad_format"
        return out
    if len(body) != 12 or any(c not in ALPHABET for c in body):
        out["reason"] = "bad_format"
        return out
    value = 0
    for c in body:
        value = (value << 5) | ALPHABET.index(c)
    plan_code = (value >> 57) & 0x7
    exp_day = (value >> 42) & 0x7FFF
    nonce = value & ((1 << 42) - 1)
    plan = CODE_PLANS.get(plan_code, "")
    if not plan:
        out["reason"] = "unknown_plan"
        return out
    # Префикс и код плана должны совпадать: SK- только для single, ST- — для остальных.
    if (prefix == SINGLE_KEY_PREFIX) != (plan_code == SINGLE_PLAN_CODE):
        out["reason"] = "prefix_plan_mismatch"
        return out
    expires = EPOCH_2020 + timedelta(days=exp_day) if exp_day else None
    out.update({"ok": True, "key": k, "plan": plan, "plan_code": plan_code, "prefix": prefix,
                "exp_day": exp_day, "expires_at": expires.isoformat() if expires else "",
                "nonce": nonce, "reason": ""})
    return out


def sign_message(key: str, plan_code: int, exp_day: int, skill: str = "") -> bytes:
    """Каноническое сообщение, которое подписывается."""
    base = f"{SIGN_MESSAGE_PREFIX}|{key.upper().strip()}|{plan_code}|{exp_day}"
    if plan_code == SINGLE_PLAN_CODE:
        base += f"|{str(skill or '').strip()}"
    return base.encode("utf-8")


# --- тарифы и списки навыков (источник правды — packs.json) -------------------
def load_tiers() -> dict:
    data = json.loads(PACKS_JSON.read_text(encoding="utf-8"))
    pricing = data.get("pricing") or {}
    out = {}
    for tier in pricing.get("tiers") or []:
        out[tier["id"]] = {
            "id": tier["id"],
            "title": tier.get("title", tier["id"]),
            "price_rub": int(tier.get("priceRub", 0) or 0),
            "period": tier.get("period", ""),
            "what": tier.get("what", ""),
            "skills": list(tier.get("skills") or tier.get("includes") or []),
        }
    return out


def load_free_skills() -> list:
    """Бесплатные навыки: из packs.json (tier free) и skills.json (free: true)."""
    names = set()
    tiers = load_tiers()
    if "free" in tiers:
        names.update(tiers["free"]["skills"])
    data = json.loads(SKILLS_JSON.read_text(encoding="utf-8"))
    for s in data.get("skills") or []:
        if s.get("free"):
            names.add(s["name"])
    return sorted(names)


def all_skill_names() -> list:
    """Все навыки каталога (skills.json)."""
    data = json.loads(SKILLS_JSON.read_text(encoding="utf-8"))
    return [s["name"] for s in data.get("skills") or []]


def plan_skills(plan: str) -> list:
    """Навыки, которые покрывает план (из packs.json), без имён вне каталога."""
    tiers = load_tiers()
    if plan not in tiers:
        return []
    known = set(all_skill_names())
    return [n for n in tiers[plan]["skills"] if n in known]


def tier_price(plan: str) -> int:
    tiers = load_tiers()
    return tiers.get(plan, {}).get("price_rub", 0)


# --- выпуск и проверка лицензии ----------------------------------------------
def load_seed(path: str | None = None) -> bytes:
    """Прочитать закрытый seed (32 байта) из файла: hex, base64 или сырые байты."""
    p = path or os.environ.get("ST_SKILLS_SIGNING_KEY", "")
    if not p:
        raise FileNotFoundError("ST_SKILLS_SIGNING_KEY is not set")
    data = Path(p).read_bytes()
    text = data.decode("ascii", "ignore").strip()
    if len(text) == 64 and all(c in "0123456789abcdefABCDEF" for c in text):
        return bytes.fromhex(text)
    try:
        raw = base64.b64decode(text, validate=True)
        if len(raw) == 32:
            return raw
    except Exception:
        pass
    if len(data) == 32:
        return data
    raise ValueError("signing key must be 32 bytes (hex, base64 or raw)")


def load_public_key() -> bytes:
    """Открытый ключ из репозитория (не секрет)."""
    if PUBLIC_KEY_B64.exists():
        return base64.b64decode(PUBLIC_KEY_B64.read_text(encoding="utf-8").strip())
    if PUBLIC_KEY_PEM.exists():
        pem = PUBLIC_KEY_PEM.read_text(encoding="utf-8")
        body = "".join(line for line in pem.splitlines() if "-----" not in line)
        return base64.b64decode(body)
    raise FileNotFoundError("public key not found in repo")


def public_key_pem(public_key: bytes) -> str:
    """SPKI PEM для Ed25519: префикс 302a300506032b6570032100 + 32 байта ключа."""
    der = bytes.fromhex("302a300506032b6570032100") + public_key
    b64 = base64.b64encode(der).decode("ascii")
    lines = [b64[i:i + 64] for i in range(0, len(b64), 64)]
    return "-----BEGIN PUBLIC KEY-----\n" + "\n".join(lines) + "\n-----END PUBLIC KEY-----\n"


def make_license(plan: str, days: int | None = None, now: datetime | None = None,
                 nonce: int | None = None, seed: bytes | None = None,
                 skill: str = "") -> dict:
    """Выпустить лицензию: вернуть dict key/plan/expires_at/signature.

    Для плана single обязателен skill — имя навыка, который открывает ключ.
    """
    if plan not in PLAN_CODES:
        raise ValueError(f"unknown plan: {plan}")
    if plan == "single":
        skill = str(skill or "").strip()
        if not skill:
            raise ValueError("plan single requires skill")
        known = set(all_skill_names())
        if skill not in known:
            raise ValueError(f"unknown skill: {skill}")
    d = PLAN_DEFAULT_DAYS[plan] if days is None else int(days)
    base = now or datetime.now(timezone.utc).replace(tzinfo=None)
    exp_day = 0 if d <= 0 else (base.date() - EPOCH_2020).days + d
    if nonce is None:
        nonce = int.from_bytes(os.urandom(8), "big") & ((1 << 42) - 1)
    key = encode_key(PLAN_CODES[plan], exp_day, nonce)
    s = seed if seed is not None else load_seed()
    signature = ed25519_sign(s, sign_message(key, PLAN_CODES[plan], exp_day, skill))
    out = {
        "version": LICENSE_VERSION,
        "key": key,
        "plan": plan,
        "expires_at": (EPOCH_2020 + timedelta(days=exp_day)).isoformat() if exp_day else "",
        "signature": base64.b64encode(signature).decode("ascii"),
    }
    if plan == "single":
        out["skill"] = skill
    return out


def verify_license(license_data: dict, now: datetime | None = None,
                   public_key: bytes | None = None) -> dict:
    """Проверить лицензию: подпись, план, срок. Возвращает dict ok/reason/plan/days_left."""
    res = {"ok": False, "reason": "", "plan": "", "key": "", "expires_at": "",
           "days_left": 0, "expired": False, "skill": ""}
    if not isinstance(license_data, dict):
        res["reason"] = "bad_license"
        return res
    key = str(license_data.get("key", "")).strip()
    parsed = decode_key(key)
    if not parsed["ok"]:
        res["reason"] = parsed["reason"] or "bad_key"
        return res
    sig_text = str(license_data.get("signature", "")).strip()
    try:
        signature = base64.b64decode(sig_text, validate=True)
    except Exception:
        res["reason"] = "bad_signature_encoding"
        return res
    pub = public_key if public_key is not None else load_public_key()
    skill = str(license_data.get("skill", "") or "")
    message = sign_message(key, parsed["plan_code"], parsed["exp_day"], skill)
    if not ed25519_verify(pub, message, signature):
        res["reason"] = "bad_signature"
        return res
    plan = parsed["plan"]
    declared = str(license_data.get("plan", "") or plan).lower()
    if declared and declared != plan:
        res["reason"] = "plan_mismatch"
        return res
    today = (now or datetime.now(timezone.utc).replace(tzinfo=None)).date()
    days_left = 0
    expired = False
    if parsed["exp_day"]:
        expires = EPOCH_2020 + timedelta(days=parsed["exp_day"])
        days_left = (expires - today).days
        expired = days_left < 0
    res.update({"ok": not expired, "reason": "expired" if expired else "",
                "plan": plan, "key": key, "expires_at": parsed["expires_at"],
                "days_left": days_left, "expired": expired, "skill": skill})
    return res


def allowed_skills(license_data: dict | None, now: datetime | None = None,
                   public_key: bytes | None = None) -> tuple:
    """Список навыков, разрешённых лицензией. Возвращает (список, статус, план)."""
    free = load_free_skills()
    if not license_data:
        return free, "no_key", "free"
    check = verify_license(license_data, now=now, public_key=public_key)
    if not check["ok"]:
        return free, check["reason"] or "invalid", check["plan"] or "free"
    plan = check["plan"]
    names = set(free)
    if plan == "single":
        skill = str(check.get("skill", "") or "")
        if not skill:
            return sorted(names), "bad_skill", plan
        names.add(skill)
        return sorted(names), "ok", plan
    if plan != "free":
        names.update(n for n in plan_skills(plan) if n)
    return sorted(names), "ok", plan


def license_file_path() -> Path:
    return Path(os.path.expanduser("~/.st-skills/license.json"))


def read_license_file(path: Path | None = None) -> dict | None:
    p = path or license_file_path()
    if not p.exists():
        return None
    try:
        return json.loads(p.read_text(encoding="utf-8"))
    except Exception:
        return None


def write_license_file(license_data: dict, path: Path | None = None) -> Path:
    p = path or license_file_path()
    p.parent.mkdir(parents=True, exist_ok=True)
    p.write_text(json.dumps(license_data, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")
    try:
        os.chmod(p, 0o600)
    except Exception:
        pass
    return p
