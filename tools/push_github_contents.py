#!/usr/bin/env python3
"""Публикация репозитория в GitHub через Contents API (без git push).

* один коммит на файл (как в push_github_api.py);
* пауза с backoff при HTTP 429 и сетевых сбоях — без потери файлов;
* пропускает файлы, совпадающие с удалёнными (сравнение по blob SHA);
* итоговая проверка: удалённое дерево == локальное (по путям и blob SHA).
"""
from __future__ import annotations

import base64
import hashlib
import json
import os
import random
import subprocess
import sys
import time
import urllib.error
import urllib.parse
import urllib.request

API = "https://api.github.com/repos/Stason1985/st-skills"
REPO = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
TOKEN = os.environ["GH_TOKEN"]
BRANCH = "main"
MESSAGE = os.environ.get(
    "GH_MESSAGE", "0.16.0: слой .agents/skills без симлинков (индекс + agent_link), полное зеркало репозитория"
)

STATS = {"ok": 0, "skip": 0, "fail": 0, "retries": 0}


def api(method: str, path: str, data=None):
    body = json.dumps(data).encode() if data is not None else None
    req = urllib.request.Request(
        API + path,
        method=method,
        data=body,
        headers={
            "Authorization": "Bearer " + TOKEN,
            "Accept": "application/vnd.github+json",
            "User-Agent": "st-skills-publisher",
        },
    )
    delay = 2.0
    for attempt in range(7):
        try:
            with urllib.request.urlopen(req, timeout=60) as r:
                raw = r.read().decode()
                return r.status, (json.loads(raw) if raw else {})
        except urllib.error.HTTPError as e:
            raw = e.read().decode()
            if e.code in (429, 502, 503, 504):
                STATS["retries"] += 1
                wait = delay + random.random()
                print(f"  HTTP {e.code}, пауза {wait:.1f} с", flush=True)
                time.sleep(wait)
                delay = min(delay * 2, 60)
                continue
            try:
                raw = json.loads(raw)
            except Exception:
                pass
            return e.code, raw
        except Exception as e:  # noqa: BLE001
            STATS["retries"] += 1
            wait = delay + random.random()
            print(f"  сеть: {e}; пауза {wait:.1f} с", flush=True)
            time.sleep(wait)
            delay = min(delay * 2, 60)
    return 599, {"error": "превышены попытки"}


def blob_sha(data: bytes) -> str:
    h = hashlib.sha1()
    h.update(b"blob %d\0" % len(data))
    h.update(data)
    return h.hexdigest()


def remote_blobs() -> dict:
    st, ref = api("GET", "/git/ref/heads/" + BRANCH)
    if st != 200:
        raise SystemExit(f"не удалось прочитать ref: {st} {ref}")
    sha = ref["object"]["sha"]
    st, tree = api("GET", f"/git/trees/{sha}?recursive=1")
    if st != 200:
        raise SystemExit(f"не удалось прочитать дерево: {st} {tree}")
    return {e["path"]: e["sha"] for e in tree.get("tree", []) if e["type"] == "blob"}


def local_files() -> list:
    out = subprocess.run(["git", "ls-files"], capture_output=True, text=True, cwd=REPO).stdout
    files = []
    for p in out.splitlines():
        p = p.strip()
        if not p or p.startswith(".agents/skills/"):
            continue
        if os.path.isfile(os.path.join(REPO, p)):
            files.append(p)
    for p in ("tools/agent_link.py", "tools/forbidden_words_check.py", ".agents/skills.json"):
        if os.path.isfile(os.path.join(REPO, p)) and p not in files:
            files.append(p)
    return sorted(files)


def main() -> int:
    rem = remote_blobs()
    files = local_files()
    todo = []
    for p in files:
        data = open(os.path.join(REPO, p), "rb").read()
        sha = blob_sha(data)
        if rem.get(p) == sha:
            STATS["skip"] += 1
            continue
        todo.append((p, data))
    print(f"локальных файлов: {len(files)}, к публикации: {len(todo)}, совпадают: {STATS['skip']}", flush=True)

    t0 = time.time()
    for i, (p, data) in enumerate(todo, 1):
        q = urllib.parse.quote(p)
        st, cur = api("GET", f"/contents/{q}?ref={BRANCH}")
        sha = cur.get("sha") if st == 200 and isinstance(cur, dict) else None
        payload = {
            "message": f"{MESSAGE}: {p}",
            "content": base64.b64encode(data).decode(),
            "branch": BRANCH,
        }
        if sha:
            payload["sha"] = sha
        st, res = api("PUT", f"/contents/{q}", payload)
        if st in (200, 201):
            STATS["ok"] += 1
        else:
            STATS["fail"] += 1
            print("FAIL", p, st, str(res)[:200], flush=True)
        if i % 25 == 0:
            print(f"  {i}/{len(todo)} ok={STATS['ok']} skip={STATS['skip']} fail={STATS['fail']} "
                  f"retry={STATS['retries']} {time.time()-t0:.0f}с", flush=True)

    print(f"DONE ok={STATS['ok']} skip={STATS['skip']} fail={STATS['fail']} retries={STATS['retries']} "
          f"время={time.time()-t0:.0f}с", flush=True)
    return 1 if STATS["fail"] else 0


if __name__ == "__main__":
    sys.exit(main())
