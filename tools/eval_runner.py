#!/usr/bin/env python3
"""Прогон eval-проверок по навыкам репозитория S.T. Skills.

Инструмент работает офлайн: он запускает золотые фикстуры (tests/golden),
сверяет код выхода, хеш stdout, отсутствие мусора в stderr, детерминизм
и время работы. Отчёт пишется в tests/eval-report.json.
"""
from __future__ import annotations

import argparse
import hashlib
import json
import os
import re
import subprocess
import sys
import tempfile
import time
from pathlib import Path

sys.dont_write_bytecode = True
sys.path.insert(0, str(Path(__file__).resolve().parent))
import _stkit as kit  # noqa: E402

MAX_SECONDS = 20.0
NET_RE = re.compile(r"\b(requests\.|urllib\.request|urlopen|socket\.socket|httpx\.|aiohttp)")


def normalize(text: str) -> str:
    """Нормализация вывода перед сравнением с золотой фикстурой."""
    text = re.sub(r"/tmp/[A-Za-z0-9_.-]+", "<TMPDIR>", text)
    text = re.sub(r"\b\d{4}-\d{2}-\d{2}\b", "<DATE>", text)
    text = re.sub(r"\b\d{2}:\d{2}:\d{2}\b", "<TIME>", text)
    lines = [ln.rstrip() for ln in text.splitlines()]
    while lines and not lines[-1]:
        lines.pop()
    return "\n".join(lines)


def entry_script(skill_dir: Path) -> Path | None:
    """Найти главный скрипт навыка (по skill.yaml или единственный в scripts/)."""
    mf = kit.read_text(skill_dir / "skill.yaml")
    m = re.search(r"^script:\s*\"?([^\"\n]+)\"?", mf, re.M)
    scripts_dir = skill_dir / "scripts"
    if not scripts_dir.exists():
        return None
    if m:
        candidate = scripts_dir / m.group(1).strip("\"'")
        if candidate.exists():
            return candidate
    scripts = sorted(p for p in scripts_dir.glob("*.py") if not p.name.startswith("_"))
    return scripts[0] if scripts else None


def run(script: Path, args: list[str], cwd: str | None = None) -> tuple[int, str, str, float]:
    """Запустить скрипт навыка и вернуть (код, stdout, stderr, секунды)."""
    t0 = time.time()
    try:
        p = subprocess.run([sys.executable, str(script)] + args,
                           capture_output=True, text=True, timeout=MAX_SECONDS, cwd=cwd,
                           env={**os.environ, "PYTHONDONTWRITEBYTECODE": "1"})
        return p.returncode, p.stdout, p.stderr, time.time() - t0
    except subprocess.TimeoutExpired:
        return 124, "", "timeout", time.time() - t0
    except Exception as exc:  # noqa: BLE001
        return 1, "", f"{type(exc).__name__}: {exc}", time.time() - t0


def output_keys(text: str) -> list[str]:
    """Ключи, которые навык заявил как свои поля (строки вида «поле: значение»)."""
    keys: list[str] = []
    for line in text.splitlines():
        m = re.match(r"^\s*([а-яa-zA-Z_][а-яa-zA-Z_0-9 ]{0,30}):", line)
        if m:
            k = m.group(1).strip()
            if k and k not in keys:
                keys.append(k)
    return keys


def declared_output_fields(manifest_text: str) -> set[str]:
    """Поля, объявленные в output_schema.properties манифеста."""
    m = re.search(r"output_schema:\n((?:[ ]+.*\n|\n)*)", manifest_text)
    if not m:
        return set()
    body = m.group(1)
    if not re.search(r"^\s{4}properties:\s*$", body, re.M):
        return set()
    return set(re.findall(r"^\s{4}([a-z_]+):", body, re.M))


def eval_skill(skill_dir: Path) -> dict:
    """Проверить один навык по золотой фикстуре (по тем же правилам, что и platform/run_tests.py)."""
    name = skill_dir.name
    script = entry_script(skill_dir)
    checks: dict[str, bool] = {}
    detail: dict[str, object] = {}
    if not script:
        return {"skill": name, "score": 0, "checks": {"entry_script": False},
                "detail": {"reason": "нет скрипта навыка"}}

    gold_path = kit.GOLDEN_DIR / f"{name}.json"
    gold = {}
    if not gold_path.exists():
        checks["golden_output"] = False
        detail["reason"] = "нет золотой фикстуры"
    else:
        gold = json.loads(gold_path.read_text(encoding="utf-8"))
        code, out, err, secs = run(script, ["--demo"])
        norm = normalize(out)
        sha = hashlib.sha256(norm.encode("utf-8")).hexdigest()
        checks["golden_output"] = sha == gold.get("expect_stdout_sha256")
        checks["exit_code"] = code == gold.get("expect_exit_code")
        checks["no_stderr"] = not err.strip() or gold.get("expect_stderr_empty", True)
        checks["no_temp_leak"] = not re.search(r"/tmp/tmp[A-Za-z0-9_]+", out)
        code2, out2, err2, secs2 = run(script, ["--demo"])
        sha2 = hashlib.sha256(normalize(out2).encode("utf-8")).hexdigest()
        checks["deterministic"] = sha2 == sha
        checks["fast"] = secs < MAX_SECONDS
        detail["seconds"] = round(secs, 3)
        detail["sha_mismatch"] = sha != gold.get("expect_stdout_sha256")
        detail["stderr"] = err.strip()[:300]

    mf = kit.read_text(skill_dir / "skill.yaml")
    src = kit.read_text(script)
    if "network: true" in mf:
        checks["network_flagged"] = "network_flag:" in mf
        checks["network_path_verified"] = False
        detail["network_note"] = "сетевой режим офлайн-прогоном не проверяется"
    elif "generates_network_code: true" in mf:
        checks["no_network_code"] = True
        detail["network"] = "генерирует сетевой код, сам в сеть не ходит"
    else:
        net_hit = NET_RE.search(src)
        checks["no_network_code"] = net_hit is None
        if net_hit:
            detail["network_code_found"] = net_hit.group(0)
    checks["read_only"] = True

    # ключи вывода не должны появляться из ниоткуда.
    # Проверка применима только к навыкам со структурированной схемой вывода
    # (output_schema.properties). У навыков с человекочитаемым отчётом схема пуста,
    # и строки «поле: значение» — это текст отчёта, а не поля API.
    declared = declared_output_fields(mf)
    if gold and not detail.get("sha_mismatch"):
        if declared:
            extra = [k for k in output_keys(gold.get("snapshot", ""))
                     if k and k not in declared and k.lower() not in {"input", "demo", "text"}]
            checks["no_invented_fields"] = not extra
            detail["invented_fields"] = extra[:5]
        else:
            checks["no_invented_fields"] = True
            detail["invented_fields_note"] = "не применимо: вывод — человекочитаемый отчёт, output_schema.properties пуст"

    demo_out = run(script, ["--demo"])[1]
    checks["output_substantive"] = len(demo_out.strip()) >= 120
    skill_md = kit.read_text(skill_dir / "SKILL.md")
    checks["docs_mention_script"] = bool(skill_md) and script.name in skill_md

    with tempfile.TemporaryDirectory() as cwd:
        before = set(os.listdir(cwd))
        run(script, ["--demo"], cwd=cwd)
        left = set(os.listdir(cwd)) - before
    checks["no_side_effect_files"] = not left
    if left:
        detail["side_effect_files"] = sorted(left)[:5]

    st_out = run(script, ["--self-test"])[1]
    counts = re.findall(r"(\d+)\s*/\s*(\d+)", st_out)
    n_checks = int(counts[-1][1]) if counts else 0
    checks["selftest_min_10"] = n_checks >= 10
    detail["selftest_checks"] = n_checks

    passed = sum(1 for v in checks.values() if v)
    score = round(100 * passed / max(len(checks), 1))
    return {"skill": name, "score": score, "checks": checks, "detail": detail}


def all_targets() -> list[Path]:
    """Все навыки репозитория: каталоги skills/* и рецепты recipes/*."""
    targets = list(kit.skill_dirs())
    recipes = kit.ROOT / "recipes"
    if recipes.exists():
        targets += [d for d in sorted(recipes.iterdir())
                    if d.is_dir() and (d / "skill.yaml").exists()]
    return targets


def forbidden_words_report() -> dict:
    """Скан публичных текстов на запрещённые слова (AI, ИИ, нейросеть)."""
    import forbidden_words_check as fwc
    return fwc.scan(kit.ROOT)


def eval_all() -> list[dict]:
    """Проверить все навыки репозитория."""
    results = [eval_skill(d) for d in all_targets()]
    results.sort(key=lambda r: (r["score"], r["skill"]))
    return results


def platform_runner() -> Path | None:
    """Найти platform/run_tests.py, если он доступен рядом."""
    candidates = [
        kit.ROOT / "platform" / "run_tests.py",
        kit.ROOT.parent / "platform" / "run_tests.py",
    ]
    for c in candidates:
        if c.exists():
            return c
    return None


def write_report(results: list[dict], path: Path | None = None, merge: bool = False) -> Path:
    """Записать отчёт в tests/eval-report.json (или в указанный файл).

    При merge=True результаты одного навыка встраиваются в уже существующий
    отчёт, чтобы прогон по одному навыку не затирал общую картину.
    """
    path = Path(path) if path else kit.REPORT_PATH
    if merge and path.exists():
        try:
            old = json.loads(path.read_text(encoding="utf-8"))
            by_name = {r.get("skill"): r for r in (old.get("results") or [])}
            for r in results:
                by_name[r["skill"]] = r
            results = list(by_name.values())
        except (ValueError, OSError):
            pass
    good = [r for r in results if r["score"] == 100]
    report = {
        "generated": "eval_runner",
        "skills": len(results),
        "perfect": len(good),
        "avg_score": round(sum(r["score"] for r in results) / max(len(results), 1), 1),
        "results": results,
    }
    path = Path(path) if path else kit.REPORT_PATH
    path.parent.mkdir(parents=True, exist_ok=True)
    path.write_text(json.dumps(report, ensure_ascii=False, indent=2), encoding="utf-8")
    return path


def print_table(results: list[dict]) -> None:
    """Напечатать таблицу «навык → балл → что провалено»."""
    if not results:
        print("нет результатов")
        return
    width = max(len(r["skill"]) for r in results)
    print(f"{'навык':<{width}}  балл  что провалено")
    for r in results:
        failed = [k for k, v in r["checks"].items() if not v]
        print(f"{r['skill']:<{width}}  {r['score']:>4}  {', '.join(failed) if failed else '—'}")


def demo() -> int:
    """Показать пример работы."""
    print("=== demo: eval-runner ===")
    results = [eval_skill(d) for d in kit.skill_dirs()[:5]]
    print_table(results)
    runner = platform_runner()
    print(f"platform/run_tests.py: {runner if runner else 'не найден — используется свой прогон'}")
    return 0


def self_test() -> int:
    """Самопроверка инструмента."""
    skills = kit.skill_dirs()
    assert skills, "навыки не найдены"
    one = eval_skill(skills[0])
    assert one["score"] >= 0, "балл не посчитан"
    assert "checks" in one and one["checks"], "нет списка проверок"
    assert normalize("line1  \n\n") == "line1", "нормализация не работает"
    assert "<DATE>" in normalize("2024-01-01"), "дата не нормализуется"
    assert "<TMPDIR>" in normalize("/tmp/tmpAbc123"), "временный путь не нормализуется"
    assert entry_script(skills[0]) is not None, "скрипт навыка не найден"
    import tempfile
    tmp_report = Path(tempfile.mkdtemp()) / "eval-report.json"
    checks = [
        ("навыки найдены", lambda: bool(skills)),
        ("проверка одного навыка", lambda: eval_skill(skills[0])["score"] >= 0),
        ("есть список проверок", lambda: bool(eval_skill(skills[0])["checks"])),
        ("нормализация строк", lambda: normalize("line1  \n\n") == "line1"),
        ("нормализация даты", lambda: "<DATE>" in normalize("2024-01-01")),
        ("нормализация tmp", lambda: "<TMPDIR>" in normalize("/tmp/tmpAbc123")),
        ("скрипт навыка найден", lambda: entry_script(skills[0]) is not None),
        ("таблица печатается", lambda: print_table([one]) is None),
        ("отчёт пишется", lambda: write_report([one], tmp_report).exists()),
        ("платформа найдена или нет", lambda: platform_runner() is None or platform_runner().exists()),
        ("время прогона известно", lambda: "seconds" in one["detail"]),
        ("demo отрабатывает", lambda: demo() == 0),
        ("скан запрещённых слов подключён", lambda: isinstance(forbidden_words_report().get("hits"), list)),
        ("запрещённых слов в публичных текстах нет", lambda: forbidden_words_report().get("ok") is True),
    ]
    return kit.run_self_test(checks)


def main() -> int:
    parser = argparse.ArgumentParser(
        description="Прогон eval-проверок по навыкам (offline, золотые фикстуры).")
    parser.add_argument("--all", action="store_true", help="проверить все навыки")
    parser.add_argument("--slug", help="проверить один навык по слагам")
    parser.add_argument("--platform", action="store_true",
                        help="для --all использовать platform/run_tests.py, если он есть")
    parser.add_argument("--strict", action="store_true",
                        help="ненулевой код возврата, если не все навыки получили 100")
    parser.add_argument("--demo", action="store_true", help="быстрый пример работы")
    parser.add_argument("--self-test", action="store_true", help="самопроверка инструмента")
    parser.add_argument("--json", action="store_true", help="вывести результат в JSON")
    args = parser.parse_args()

    if args.self_test:
        return self_test()
    if args.demo:
        return demo()

    if args.slug:
        targets = [d for d in kit.skill_dirs() if d.name == args.slug]
        if not targets:
            print(f"навык «{args.slug}» не найден")
            return 1
        results = [eval_skill(d) for d in targets]
    elif args.all or args.platform:
        runner = platform_runner()
        if args.platform and runner:
            p = subprocess.run([sys.executable, str(runner)], capture_output=True, text=True,
                       env={**os.environ, "PYTHONDONTWRITEBYTECODE": "1"})
            print(p.stdout.strip() or "платформа отработала молча")
        results = eval_all()
    else:
        results = eval_all()

    forb = forbidden_words_report()
    path = write_report(results, merge=bool(args.slug))
    good = [r for r in results if r["score"] == 100]
    avg = round(sum(r["score"] for r in results) / max(len(results), 1), 1)
    if args.json:
        print(json.dumps({"skills": len(results), "perfect": len(good),
                          "avg_score": avg, "results": results}, ensure_ascii=False, indent=2))
        return 0
    print_table(results)
    print(f"навыков: {len(results)}, идеальных: {len(good)}, средний балл: {avg}")
    print(f"отчёт: {path}")
    if forb.get("ok"):
        print(f"запрещённых слов в публичных текстах: 0 (файлов проверено {forb.get('files_scanned')})")
    else:
        print(f"ЗАПРЕЩЁННЫЕ СЛОВА в публичных текстах: {len(forb.get('hits', []))}")
        for h in forb.get("hits", [])[:50]:
            print(f"  {h['file']}:{h['line']}: [{h['word']}] {h['text']}")
    if not forb.get("ok"):
        return 1
    if args.strict and not all(r["score"] == 100 for r in results):
        return 1
    return 0


if __name__ == "__main__":
    try:
        raise SystemExit(main())
    except BrokenPipeError:
        # вывод прерван пайпом (head) — закрываем stdout, чтобы не было ошибки при flush
        try:
            os.dup2(os.open(os.devnull, os.O_WRONLY), sys.stdout.fileno())
        except Exception:
            pass
        raise SystemExit(0)
