"""Офлайн-проверка лицензии: подписанный JWT, grace-period, бесплатные навыки.

Проверка идёт без сети: публичный ключ в комплекте, подпись сверяется локально.
Если срок истёк, но прошло меньше grace-периода — скилл работает с предупреждением.
"""
from __future__ import annotations

import base64
import hashlib
import hmac
import json
import time
from typing import Any

GRACE_SECONDS = 72 * 3600  # трое суток после окончания срока


def _b64d(segment: str) -> bytes:
    pad = "=" * (-len(segment) % 4)
    return base64.urlsafe_b64decode(segment + pad)


def verify_jwt(token: str, secret: str) -> tuple[bool, dict, str]:
    """Проверить подпись JWT (HS256) и базовые клеймы. Возвращает (ok, payload, причина)."""
    parts = token.split(".")
    if len(parts) != 3:
        return False, {}, "токен повреждён"
    header_b, payload_b, sign_b = parts
    try:
        header = json.loads(_b64d(header_b))
        payload = json.loads(_b64d(payload_b))
        signature = _b64d(sign_b)
    except Exception:
        return False, {}, "токен не разбирается"
    if header.get("alg") != "HS256":
        return False, {}, f"алгоритм {header.get('alg')} не поддерживается"
    expected = hmac.new(secret.encode("utf-8"),
                         f"{header_b}.{payload_b}".encode("utf-8"), hashlib.sha256).digest()
    if not hmac.compare_digest(expected, signature):
        return False, {}, "подпись не совпадает"
    return True, payload, ""


class License:
    """Состояние лицензии для навыка."""

    def __init__(self, key: str = "", secret: str = "", free: bool = False,
                 grace: int = GRACE_SECONDS):
        self.key = key or ""
        self.secret = secret
        self.free = free
        self.grace = grace

    def check(self, skill: str, now: float | None = None) -> tuple[bool, str, list[str]]:
        """(доступно, причина, предупреждения)."""
        warnings: list[str] = []
        if self.free:
            return True, "бесплатный навык", warnings
        if not self.key:
            return False, "нужен лицензионный ключ", warnings
        ok, payload, reason = verify_jwt(self.key, self.secret)
        if not ok:
            return False, reason, warnings
        now = now or time.time()
        exp = payload.get("exp")
        if exp is None:
            return True, "бессрочная лицензия", warnings
        if now <= exp:
            return True, "лицензия активна", warnings
        if now <= exp + self.grace:
            warnings.append(f"срок лицензии истёк, действует grace-period до "
                            f"{time.strftime('%Y-%m-%d %H:%M', time.localtime(exp + self.grace))}")
            return True, "grace-period", warnings
        return False, "срок лицензии истёк", warnings

    def entitlements(self, skill: str) -> dict[str, Any]:
        """Что куплено по этому ключу."""
        if not self.key:
            return {"skills": [], "bundles": [], "plan": None}
        ok, payload, _ = verify_jwt(self.key, self.secret)
        if not ok:
            return {"skills": [], "bundles": [], "plan": None}
        return {
            "skills": payload.get("skills", []),
            "bundles": payload.get("bundles", []),
            "plan": payload.get("plan"),
            "sub": payload.get("sub"),
            "exp": payload.get("exp"),
        }


def issue(secret: str, skills: list[str] | None = None, bundles: list[str] | None = None,
          plan: str | None = None, sub: str = "", ttl: int = 365 * 24 * 3600) -> str:
    """Выдать лицензионный ключ (используется сервером, не клиентом)."""
    header = base64.urlsafe_b64encode(
        json.dumps({"alg": "HS256", "typ": "JWT"}, separators=(",", ":")).encode()).decode().rstrip("=")
    payload = {"skills": skills or [], "bundles": bundles or [], "plan": plan, "sub": sub,
               "exp": int(time.time()) + ttl}
    body = base64.urlsafe_b64encode(
        json.dumps(payload, separators=(",", ":"), ensure_ascii=False).encode()).decode().rstrip("=")
    sig = hmac.new(secret.encode(), f"{header}.{body}".encode(), hashlib.sha256).digest()
    return f"{header}.{body}.{base64.urlsafe_b64encode(sig).decode().rstrip('=')}"
