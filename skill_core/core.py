"""Единый core для всех навыков S.T.

Один контракт на 86 навыков:
  * единый формат ответа  {ok, data, warnings, errors}
  * единые коды возврата    0 ok / 1 ошибка данных / 2 ошибка выполнения / 3 нарушение контракта
  * запрет сети по умолчанию (network: false в манифесте)
  * --dry-run: ничего не пишем, только показываем, что было бы сделано
  * валидация входа/выхода по JSON Schema из манифеста
"""
from __future__ import annotations

import json
import os
import socket
import sys
from typing import Any

__version__ = "1.0.0"

# Единые коды возврата
EXIT_OK = 0
EXIT_DATA = 1
EXIT_RUNTIME = 2
EXIT_CONTRACT = 3

EXIT_NAMES = {
    EXIT_OK: "ok",
    EXIT_DATA: "data_error",
    EXIT_RUNTIME: "runtime_error",
    EXIT_CONTRACT: "contract_error",
}


class SkillError(Exception):
    """Ошибка с кодом возврата."""

    def __init__(self, message: str, code: int = EXIT_DATA, warnings: list[str] | None = None):
        super().__init__(message)
        self.message = message
        self.code = code
        self.warnings = warnings or []


class NetworkBlocked(SkillError):
    def __init__(self, host: str):
        super().__init__(f"сетевой доступ запрещён манифестом (network: false): {host}", EXIT_RUNTIME)
        self.host = host


# ---------------------------------------------------------------- сеть
def block_network() -> None:
    """Запретить исходящие соединения (манифест: network: false)."""
    real_connect = socket.socket.connect

    def guard(self, address):  # noqa: ANN001
        raise NetworkBlocked(str(address))

    def guard_ex(self, *args, **kwargs):  # noqa: ANN001, ANN002, ANN003
        raise NetworkBlocked("unknown")

    socket.socket.connect = guard
    socket.socket.connect_ex = guard_ex


def unblock_network() -> None:
    import importlib
    importlib.reload(socket)


# ---------------------------------------------------------------- схема
def _types_ok(value: Any, spec: dict) -> tuple[bool, str]:
    t = spec.get("type")
    if t is None:
        return True, ""
    types = t if isinstance(t, list) else [t]
    checks = {
        "object": lambda v: isinstance(v, dict),
        "array": lambda v: isinstance(v, list),
        "string": lambda v: isinstance(v, str),
        "number": lambda v: isinstance(v, (int, float)) and not isinstance(v, bool),
        "integer": lambda v: isinstance(v, int) and not isinstance(v, bool),
        "boolean": lambda v: isinstance(v, bool),
        "null": lambda v: v is None,
    }
    for name in types:
        fn = checks.get(name)
        if fn and fn(value):
            return True, ""
    return False, f"ожидался тип {t}, получен {type(value).__name__}"


def validate(value: Any, schema: dict | None) -> tuple[bool, str]:
    """Минимальная валидация по JSON Schema: type, required, properties, items."""
    if not schema:
        return True, ""
    ok, err = _types_ok(value, schema)
    if not ok:
        return False, err
    if isinstance(value, dict):
        for key in schema.get("required", []):
            if key not in value:
                return False, f"нет обязательного поля «{key}»"
        props = schema.get("properties", {})
        for key, spec in props.items():
            if key in value:
                sub_ok, sub_err = validate(value[key], spec)
                if not sub_ok:
                    return False, f"поле «{key}»: {sub_err}"
    if isinstance(value, list) and "items" in schema:
        for item in value:
            sub_ok, sub_err = validate(item, schema["items"])
            if not sub_ok:
                return False, f"элемент списка: {sub_err}"
    return True, ""


# ---------------------------------------------------------------- манифест
def load_manifest(path: str) -> dict:
    """Прочитать skill.yaml без внешних зависимостей (минимальный YAML)."""
    with open(path, encoding="utf-8") as fh:
        text = fh.read()
    try:
        import yaml  # type: ignore
        return yaml.safe_load(text) or {}
    except Exception:
        return _mini_yaml(text)


def _mini_yaml(text: str) -> dict:
    """Мини-парсер YAML: отступы, словари, списки, строки, числа, bool."""
    root: dict = {}
    stack: list[tuple[int, Any]] = [(-1, root)]

    def scalar(raw: str) -> Any:
        raw = raw.strip()
        if raw.startswith(("'", '"')) and raw.endswith(("'", '"')) and len(raw) > 1:
            return raw[1:-1]
        low = raw.lower()
        if low in ("true", "yes"):
            return True
        if low in ("false", "no"):
            return False
        if low in ("null", "~", ""):
            return None
        try:
            return int(raw)
        except ValueError:
            pass
        try:
            return float(raw)
        except ValueError:
            pass
        return raw

    lines = [ln for ln in text.splitlines() if ln.strip() and not ln.strip().startswith("#")]
    i = 0
    while i < len(lines):
        line = lines[i]
        indent = len(line) - len(line.lstrip())
        body = line.strip()
        while stack and stack[-1][0] >= indent:
            stack.pop()
        parent = stack[-1][1]
        if body.startswith("- "):
            item = body[2:].strip()
            if isinstance(parent, list):
                parent.append(scalar(item))
            i += 1
            continue
        if ":" not in body:
            i += 1
            continue
        key, _, rest = body.partition(":")
        key = key.strip()
        rest = rest.strip()
        if rest:
            parent[key] = scalar(rest)
            i += 1
            continue
        # блок ниже: список или словарь — решаем по первой непустой строке
        nxt = lines[i + 1] if i + 1 < len(lines) else ""
        nxt_indent = len(nxt) - len(nxt.lstrip()) if nxt else indent
        if nxt.strip().startswith("- ") and nxt_indent > indent:
            arr: list = []
            parent[key] = arr
            stack.append((indent, arr))
            i += 1
            continue
        obj: dict = {}
        parent[key] = obj
        stack.append((indent, obj))
        i += 1
    return root


# ---------------------------------------------------------------- ответ
def envelope(data: Any = None, warnings: list[str] | None = None,
             errors: list[str] | None = None, ok: bool = True) -> dict:
    """Единый формат ответа для людей и агентов."""
    return {
        "ok": bool(ok),
        "data": data if data is not None else {},
        "warnings": warnings or [],
        "errors": errors or [],
    }


def emit(payload: dict, code: int = EXIT_OK, stream=None) -> int:
    stream = stream or sys.stdout
    payload = dict(payload)
    payload.setdefault("ok", code == EXIT_OK)
    payload.setdefault("data", {})
    payload.setdefault("warnings", [])
    payload.setdefault("errors", [])
    payload["exit_code"] = code
    payload["exit_code_name"] = EXIT_NAMES.get(code, "unknown")
    json.dump(payload, stream, ensure_ascii=False, indent=2)
    stream.write("\n")
    return code


# ---------------------------------------------------------------- runner
class SkillRunner:
    """Тонкий адаптер: бизнес-логика скилла + единая обвязка core."""

    def __init__(self, manifest: dict, run_fn, version: str | None = None):
        self.manifest = manifest
        self.run_fn = run_fn
        self.version = version or manifest.get("version", "0.0.0")

    # -- контракт
    def input_schema(self) -> dict:
        return self.manifest.get("input_schema") or {}

    def output_schema(self) -> dict:
        return self.manifest.get("output_schema") or {}

    def is_read_only(self) -> bool:
        return bool(self.manifest.get("read_only", True))

    def network_allowed(self) -> bool:
        return bool(self.manifest.get("network", False))

    # -- запуск
    def run(self, payload: Any = None, dry_run: bool = False) -> tuple[dict, int]:
        warnings: list[str] = []
        errors: list[str] = []

        if not self.network_allowed():
            block_network()

        ok, err = validate(payload, self.input_schema())
        if not ok:
            unblock_network()
            return envelope(errors=[f"вход не прошёл схему: {err}"], ok=False), EXIT_DATA

        try:
            result = self.run_fn(payload, dry_run=dry_run)
        except SkillError as exc:
            unblock_network()
            return envelope(errors=[exc.message], warnings=exc.warnings, ok=False), exc.code
        except Exception as exc:  # noqa: BLE001
            unblock_network()
            return envelope(errors=[f"{type(exc).__name__}: {exc}"], ok=False), EXIT_RUNTIME
        finally:
            if not self.network_allowed():
                unblock_network()

        if isinstance(result, tuple) and len(result) == 2:
            data, extra_warnings = result
            warnings.extend(extra_warnings or [])
        else:
            data = result

        ok, err = validate(data, self.output_schema())
        if not ok:
            return envelope(data=data, warnings=warnings,
                            errors=[f"выход не прошёл схему: {err}"], ok=False), EXIT_CONTRACT

        return envelope(data=data, warnings=warnings), EXIT_OK


def main(runner: SkillRunner, argv: list[str] | None = None) -> int:
    """CLI-точка адаптера: единый набор флагов для всех навыков."""
    import argparse

    argv = list(argv if argv is not None else sys.argv[1:])
    ap = argparse.ArgumentParser(add_help=False)
    ap.add_argument("--help", "-h", action="store_true")
    ap.add_argument("--demo", action="store_true")
    ap.add_argument("--self-test", action="store_true")
    ap.add_argument("--dry-run", action="store_true")
    ap.add_argument("--input", default="")
    ap.add_argument("--json", action="store_true")
    ap.add_argument("rest", nargs="*")
    args = ap.parse_args(argv)

    manifest = runner.manifest
    if args.help:
        ap.print_help()
        print(f"\nНавык: {manifest.get('name')}  версия {runner.version}")
        print(f"Сети: {'разрешена' if runner.network_allowed() else 'запрещена'}  "
              f"режим: {'чтение' if runner.is_read_only() else 'запись'}")
        if manifest.get("summary"):
            print(f"\n{manifest['summary']}")
        return EXIT_OK

    raw_text = ""
    if args.input:
        raw_text = args.input
        if os.path.exists(raw_text):
            with open(raw_text, encoding="utf-8") as fh:
                raw_text = fh.read()
    payload: dict = {"input": raw_text, "text": raw_text, "args": list(args.rest)}
    if args.demo:
        payload["demo"] = True

    if args.self_test:
        return runner.self_test() if hasattr(runner, "self_test") else EXIT_CONTRACT

    result, code = runner.run(payload, dry_run=args.dry_run)
    return emit(result, code)
