#!/usr/bin/env python3
"""MCP-сервер «lead-form-check» — JSON-RPC 2.0 поверх stdio, только стандартная библиотека.

Сгенерирован скилл-билдером. Реализует initialize, tools/list и tools/call.
"""
from __future__ import annotations

import json
import sys
from pathlib import Path

SERVER_NAME = "lead-form-check"
SERVER_VERSION = "0.1.0"
TOOLS = [
    {
        "name": "lead-form-check_demo",
        "description": "Проверка формы заявки: обязательные поля, подписи, отправка",
        "inputSchema": {
            "type": "object",
            "properties": {"text": {"type": "string", "description": "Входные данные"}},
            "required": [],
        },
    },
]


def run_demo(text: str = "") -> dict:
    """Полезная нагрузка инструмента: собственный текст, без сети."""
    value = (text or "").strip()
    return {
        "ok": True,
        "tool": SERVER_NAME + "_demo",
        "input_chars": len(value),
        "result": value or "lead-form-check готов к работе (демо-режим, офлайн)",
    }


def handle(msg: dict) -> dict | None:
    method = msg.get("method")
    rid = msg.get("id")
    if method == "initialize":
        result = {
            "protocolVersion": "2024-11-05",
            "capabilities": {"tools": {}},
            "serverInfo": {"name": SERVER_NAME, "version": SERVER_VERSION},
        }
    elif method == "tools/list":
        result = {"tools": TOOLS}
    elif method == "tools/call":
        params = msg.get("params") or {}
        args = params.get("arguments") or {}
        if params.get("name") != SERVER_NAME + "_demo":
            if rid is None:
                return None
            return {"jsonrpc": "2.0", "id": rid,
                    "error": {"code": -32601, "message": "unknown tool"}}
        payload = run_demo(str(args.get("text", "")))
        result = {"content": [{"type": "text", "text": json.dumps(payload, ensure_ascii=False)}]}
    elif method in ("notifications/initialized", "notifications/cancelled"):
        return None
    else:
        if rid is None:
            return None
        return {"jsonrpc": "2.0", "id": rid,
                "error": {"code": -32601, "message": f"method not found: {method}"}}
    if rid is None:
        return None
    return {"jsonrpc": "2.0", "id": rid, "result": result}


def main() -> int:
    for line in sys.stdin:
        line = line.strip()
        if not line:
            continue
        try:
            msg = json.loads(line)
        except json.JSONDecodeError:
            continue
        resp = handle(msg)
        if resp is not None:
            sys.stdout.write(json.dumps(resp, ensure_ascii=False) + "\n")
            sys.stdout.flush()
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
