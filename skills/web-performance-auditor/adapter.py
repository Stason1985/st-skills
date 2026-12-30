"""Адаптер навыка «web-performance-auditor»: единый контракт поверх бизнес-логики.

Контракт: {ok, data, warnings, errors}, коды 0/1/2/3,
сеть запрещена, --dry-run ничего не пишет.
"""
from __future__ import annotations

import json
import os
import subprocess
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.dirname(HERE)
sys.path.insert(0, os.path.join(ROOT, "..", "..", "platform", "skill-core"))

from skill_core import SkillRunner, emit, load_manifest, main as core_main  # noqa: E402

SCRIPT = os.path.join(HERE, "scripts", 'page_speed_checklist.py')


def _run(payload, dry_run=False):
    args = []
    if payload.get("demo"):
        args.append("--demo")
    if payload.get("input"):
        args += ["--input", str(payload["input"])]
    if dry_run:
        args.append("--dry-run")
    if payload.get("args"):
        args += list(payload["args"])
    proc = subprocess.run([sys.executable, SCRIPT] + args,
                          capture_output=True, text=True, timeout=120)
    if proc.returncode != 0:
        raise RuntimeError(proc.stderr.strip()[:500] or f"код выхода {proc.returncode}")
    return {"stdout": proc.stdout, "exit_code": proc.returncode}


def build():
    manifest = load_manifest(os.path.join(HERE, "skill.yaml"))
    return SkillRunner(manifest, _run)


if __name__ == "__main__":
    runner = build()
    sys.exit(core_main(runner))
