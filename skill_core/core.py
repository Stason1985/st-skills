"""Единый core для всех навыков S.T.

Один контракт на 86 навыков:
  * единый формат ответа  {ok, data, warnings, errors}
  * единые коды возврата    0 ok / 1 ошибка ввода или выполнения / 2 найдены проблемы (ok=true) / 3 прочее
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

# Единые коды возврата.
# 0 — успех; 1 — ошибка ввода или выполнения (runtime_error);
# 2 — «найдены проблемы»: результат валиден, отдаётся как ok=true с сохранённым stdout;
# 3 — прочее (нарушение контракта).
EXIT_OK = 0
EXIT_RUNTIME = 1
EXIT_ISSUES = 2
EXIT_CONTRACT = 3

# Историческое имя кода 1 (ошибка данных) — оставлено как псевдоним.
EXIT_DATA = EXIT_RUNTIME

EXIT_NAMES = {
    EXIT_OK: "ok",
    EXIT_RUNTIME: "runtime_error",
    EXIT_ISSUES: "issues_found",
    EXIT_CONTRACT: "contract_error",
}


class SkillError(Exception):
    """Ошибка с кодом возврата."""

    def __init__(self, message: str, code: int = EXIT_RUNTIME, warnings: list[str] | None = None):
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


# ---------------------------------------------------------------- коды скриптов
INPUT_ERROR_MARKERS = (
    "usage:", "нужен --", "нужно --", "файл не найден",
    "каталог не найден", "нет файла", "файл не существует",
    "не поддерживается", "вход пуст", "список ссылок пуст",
    "нужно минимум", "traceback", "error: usage",
)


def _looks_like_input_error(text: str) -> bool:
    """Похоже ли сообщение на ошибку ввода, а не на отчёт с замечаниями."""
    low = (text or "").strip().lower()
    if not low:
        return False
    head = low[:400]
    return any(marker in head for marker in INPUT_ERROR_MARKERS)


def interpret_script_exit(returncode: int, stdout: str = "", stderr: str = "") -> tuple[int, str | None]:
    """Перевести код выхода скрипта в код core и текст ошибки.

    0 — успех;
    2 — «найдены проблемы»: отчёт есть, ошибкой не считаем (ok=true, stdout сохраняется);
    1 — ошибка ввода (usage, нет файла, неверный аргумент);
    3 и прочие — прочая ошибка.
    """
    out = (stdout or "").strip()
    err = (stderr or "").strip()
    if returncode == 0:
        return EXIT_OK, None
    if returncode == EXIT_ISSUES:
        # 2 — «найдены проблемы» только если скрипт отдал отчёт и не просил ввод;
        # usage/ошибка ввода на stdout или stderr — это runtime_error.
        if err or not out or _looks_like_input_error(out) or _looks_like_input_error(err):
            return EXIT_RUNTIME, (err or out or f"код выхода {returncode}")[:500]
        return EXIT_ISSUES, None
    if returncode == EXIT_RUNTIME:
        return EXIT_RUNTIME, (err or out or f"код выхода {returncode}")[:500]
    return EXIT_CONTRACT, (err or out or f"код выхода {returncode}")[:500]


# ---------------------------------------------------------------- самопроверка
def self_test() -> int:
    """Самопроверка core: не меньше 10 проверок, печать отчёта."""
    checks: list[tuple[str, bool]] = []

    def check(name: str, cond: bool) -> None:
        checks.append((name, bool(cond)))

    check("код 0 = успех", EXIT_OK == 0)
    check("код 1 = ошибка ввода", EXIT_DATA == 1)
    check("код 2 = найдены проблемы", EXIT_ISSUES == 2)
    check("код 3 = прочая ошибка", EXIT_CONTRACT == 3)
    check("имя кода 2 = issues_found", EXIT_NAMES[EXIT_ISSUES] == "issues_found")
    check("имя кода 1 = runtime_error", EXIT_NAMES[EXIT_DATA] == "runtime_error")

    code, err = interpret_script_exit(0, "отчёт", "")
    check("скрипт 0 = ok без ошибки", code == EXIT_OK and err is None)
    code, err = interpret_script_exit(2, "найдено 5 замечаний", "")
    check("скрипт 2 = issues_found без ошибки", code == EXIT_ISSUES and err is None)
    code, err = interpret_script_exit(2, "", "usage: скрипт [-h]")
    check("скрипт 2 с usage = ошибка ввода", code == EXIT_DATA and err is not None)
    code, err = interpret_script_exit(1, "", "Файл не найден")
    check("скрипт 1 = ошибка ввода", code == EXIT_DATA and err == "Файл не найден")
    code, err = interpret_script_exit(3, "", "сбой")
    check("скрипт 3 = прочая ошибка", code == EXIT_CONTRACT and err == "сбой")

    env = envelope(data={"stdout": "x"}, warnings=["w"])
    check("envelope: ok по умолчанию", env["ok"] is True)
    check("envelope: пустой data", envelope()["data"] == {})
    check("envelope: warnings и errors", env["warnings"] == ["w"] and env["errors"] == [])

    ok, err = validate({"a": 1}, {"type": "object", "properties": {"a": {"type": "integer"}}})
    check("validate: корректный объект", ok and not err)
    ok, err = validate({}, {"type": "object", "required": ["a"]})
    check("validate: нет обязательного поля", not ok and bool(err))

    # runner: код 2 = «найдены проблемы» -> ok=true, stdout сохранён
    runner = SkillRunner({}, lambda payload, dry_run=False: ({"stdout": "отчёт"}, ["замечание"], EXIT_ISSUES))
    env, code = runner.run({"input": "x"})
    check("runner: код 2 = ok:true", env["ok"] is True and code == EXIT_ISSUES)
    check("runner: код 2 сохраняет stdout", env["data"].get("stdout") == "отчёт")
    check("runner: код 2 сохраняет warnings", env["warnings"] == ["замечание"])

    # runner: код 1 = runtime_error
    def _fail(payload, dry_run=False):
        raise SkillError("Файл не найден", EXIT_RUNTIME)

    runner1 = SkillRunner({}, _fail)
    env, code = runner1.run({"input": "x"})
    check("runner: код 1 = runtime_error", env["ok"] is False and code == EXIT_RUNTIME)
    check("runner: код 1 = текст ошибки", env["errors"] and "не найден" in env["errors"][0])

    # runner: код 3 = contract_error
    def _contract(payload, dry_run=False):
        raise SkillError("нарушение контракта", EXIT_CONTRACT)

    env, code = SkillRunner({}, _contract).run({"input": "x"})
    check("runner: код 3 = contract_error", env["ok"] is False and code == EXIT_CONTRACT)

    passed = sum(1 for _, good in checks if good)
    for name, good in checks:
        print(f"[{'OK' if good else 'FAIL'}] {name}")
    print(f"проверок: {len(checks)}, успешно: {passed}")
    return 0 if passed == len(checks) else 1


# ---------------------------------------------------------------- самопроверка адаптера
def adapter_self_test(mod: dict) -> int:
    """Самопроверка адаптера: контракт кодов и доставка входа (не меньше 10 проверок).

    mod — globals() адаптера: нужны FILE_FLAG, TEXT_FLAG, TEXT_FLAG_KIND, _run, subprocess.
    """
    import types

    checks: list[tuple[str, bool]] = []

    def check(name: str, cond: bool) -> None:
        checks.append((name, bool(cond)))

    file_flag = mod.get("FILE_FLAG", "")
    text_flag = mod.get("TEXT_FLAG", "")
    kind = mod.get("TEXT_FLAG_KIND", "path")
    run_fn = mod.get("_run")

    check("FILE_FLAG задан", isinstance(file_flag, str))
    check("TEXT_FLAG задан", isinstance(text_flag, str))
    check("TEXT_FLAG_KIND = path или content", kind in ("path", "content"))
    check("_run определён", callable(run_fn))

    code, err = interpret_script_exit(0, "отчёт", "")
    check("код 0 = ok", code == EXIT_OK and err is None)
    code, err = interpret_script_exit(2, "найдено 5 замечаний", "")
    check("код 2 = найдены проблемы", code == EXIT_ISSUES and err is None)
    code, err = interpret_script_exit(1, "", "Файл не найден")
    check("код 1 = runtime_error", code == EXIT_RUNTIME and err is not None)
    code, err = interpret_script_exit(3, "", "сбой")
    check("код 3 = прочее", code == EXIT_CONTRACT and err is not None)

    fake = types.SimpleNamespace(returncode=0, stdout="отчёт", stderr="")
    calls: list[list[str]] = []
    original = mod["subprocess"].run

    def _fake_run(cmd, *a, **kw):
        calls.append(list(cmd))
        return fake

    mod["subprocess"].run = _fake_run
    try:
        result = run_fn({"input": "", "text": ""})
        check("успешный запуск вернул результат", isinstance(result, tuple))

        fake.returncode = 2
        fake.stdout = "P0 — критичное замечание"
        fake.stderr = ""
        result = run_fn({"input": "", "text": ""})
        ok_issues = (isinstance(result, tuple) and len(result) == 3
                     and result[2] == EXIT_ISSUES
                     and result[0].get("stdout") == fake.stdout)
        check("код 2 = ok:true с сохранённым stdout", ok_issues)

        fake.returncode = 1
        fake.stdout = ""
        fake.stderr = "Файл не найден"
        raised = False
        try:
            run_fn({"input": "", "text": ""})
        except SkillError as exc:
            raised = exc.code == EXIT_RUNTIME
        check("код 1 = runtime_error", raised)

        # доставка входа: путь файла должен дойти до скрипта
        import tempfile
        tmp = os.path.join(tempfile.gettempdir(), "st-selftest-input.html")
        with open(tmp, "w", encoding="utf-8") as fh:
            fh.write("<html><head><title>t</title></head><body></body></html>")
        fake.returncode = 0
        fake.stdout = "отчёт"
        fake.stderr = ""
        calls.clear()
        run_fn({"input": tmp, "text": "<html></html>"})
        argv = calls[-1] if calls else []
        if file_flag:
            check("путь файла дошёл до скрипта", file_flag in argv and tmp in argv)
        elif text_flag:
            if kind == "path":
                check("путь файла дошёл до скрипта", text_flag in argv and tmp in argv)
            else:
                check("содержимое файла дошло до скрипта", text_flag in argv
                      and "<html>" in argv[argv.index(text_flag) + 1])
        else:
            check("входной флаг не задан — проверка пропущена", True)
    finally:
        mod["subprocess"].run = original

    passed = sum(1 for _, good in checks if good)
    for name, good in checks:
        print(f"[{'OK' if good else 'FAIL'}] {name}")
    print(f"проверок: {len(checks)}, успешно: {passed}")
    return 0 if passed == len(checks) else 1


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
    def self_test(self) -> int:
        """Самопроверка core (используется адаптерами через --self-test)."""
        return self_test()

    def run(self, payload: Any = None, dry_run: bool = False) -> tuple[dict, int]:
        warnings: list[str] = []
        errors: list[str] = []

        if not self.network_allowed():
            block_network()

        ok, err = validate(payload, self.input_schema())
        if not ok:
            unblock_network()
            return envelope(errors=[f"вход не прошёл схему: {err}"], ok=False), EXIT_RUNTIME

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

        code = EXIT_OK
        if isinstance(result, tuple) and len(result) == 3:
            data, extra_warnings, code = result
            warnings.extend(extra_warnings or [])
        elif isinstance(result, tuple) and len(result) == 2:
            data, extra_warnings = result
            warnings.extend(extra_warnings or [])
        else:
            data = result

        ok, err = validate(data, self.output_schema())
        if not ok:
            return envelope(data=data, warnings=warnings,
                            errors=[f"выход не прошёл схему: {err}"], ok=False), EXIT_CONTRACT

        # Код 2 = «найдены проблемы»: результат валиден, отдаём как успех.
        if code == EXIT_ISSUES:
            return envelope(data=data, warnings=warnings, ok=True), EXIT_ISSUES

        return envelope(data=data, warnings=warnings), code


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

    # Вход может быть путём к файлу или готовым текстом.
    # Навыки с файловым флагом должны получить путь, текстовые — содержимое,
    # поэтому отдаём и то, и другое: input — путь (если это файл), text — содержимое.
    raw_text = ""
    input_value = ""
    if args.input:
        raw_text = args.input
        if os.path.exists(raw_text) and os.path.isfile(raw_text):
            input_value = raw_text
            try:
                with open(raw_text, encoding="utf-8") as fh:
                    raw_text = fh.read()
            except (OSError, UnicodeDecodeError):
                raw_text = ""
        else:
            input_value = raw_text
    payload: dict = {"input": input_value, "text": raw_text, "args": list(args.rest)}
    if args.demo:
        payload["demo"] = True

    if args.self_test:
        if hasattr(runner, "self_test"):
            return runner.self_test()
        return self_test()

    result, code = runner.run(payload, dry_run=args.dry_run)
    emitted = emit(result, code)
    # «найдены проблемы» — результат валиден, процесс завершается успешно
    return EXIT_OK if result.get("ok") else emitted
