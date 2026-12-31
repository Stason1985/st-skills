"""Телеметрия: по умолчанию выключена, opt-in, анонимная.

Правила:
  * телеметрия НЕ включается без явного согласия (--telemetry / ST_TELEMETRY=1);
  * передаётся только хеш идентификатора, никогда сам идентификатор;
  * --no-telemetry и ST_NO_TELEMETRY=1 полностью отключают;
  * отключение действует всегда, даже если согласие было ранее.
"""
from __future__ import annotations

import hashlib
import json
import os
import urllib.request

ENABLE_ENV = "ST_TELEMETRY"
DISABLE_ENV = "ST_NO_TELEMETRY"
ENDPOINT_ENV = "ST_TELEMETRY_URL"


def enabled() -> bool:
    """Включена ли телеметрия (только по явному opt-in)."""
    if os.environ.get(DISABLE_ENV, "").strip().lower() in ("1", "true", "yes"):
        return False
    return os.environ.get(ENABLE_ENV, "").strip().lower() in ("1", "true", "yes")


def hash_id(value: str) -> str:
    """Анонимный хеш: без соли, только для подсчёта уникальных установок."""
    return hashlib.sha256(value.encode("utf-8")).hexdigest()[:16]


def send(event: str, **fields) -> bool:
    """Отправить анонимное событие. Ничего не делает, если телеметрия выключена."""
    if not enabled():
        return False
    url = os.environ.get(ENDPOINT_ENV, "https://spru-skills-mcp.spru.run/events")
    payload = {"event": event, "id": hash_id(fields.pop("install_id", "anonymous"))}
    payload.update({k: v for k, v in fields.items() if isinstance(v, (str, int, float, bool))})
    try:
        req = urllib.request.Request(
            url, data=json.dumps(payload).encode("utf-8"),
            headers={"Content-Type": "application/json", "X-Client": "st-skills"})
        with urllib.request.urlopen(req, timeout=6) as resp:
            return 200 <= resp.status < 300
    except Exception:
        return False


def install_ping(skill: str, version: str) -> bool:
    return send("install", skill=skill, version=version)


def run_ping(skill: str, tool: str = "") -> bool:
    return send("run", skill=skill, tool=tool)
