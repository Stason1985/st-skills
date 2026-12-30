#!/usr/bin/env bash
# Установка lead-form-check (skill + MCP).
set -euo pipefail
DIR="$(cd "$(dirname "$0")" && pwd)"

echo "== проверка =="
python3 --version
python3 "$DIR/skills/lead-form-check/scripts/lead-form-check.py" --help >/dev/null
python3 "$DIR/skills/lead-form-check/scripts/lead-form-check.py" --demo >/dev/null

echo "== копирование скилла =="
TARGET="${SKILLS_DIR:-$HOME/.claude/skills}"
mkdir -p "$TARGET/lead-form-check"
cp -r "$DIR/skills/lead-form-check/." "$TARGET/lead-form-check/"
echo "Скилл установлен: $TARGET/lead-form-check"

echo "== MCP =="
echo 'Сервер запускается так:'
echo "  python3 $DIR/skills/lead-form-check/scripts/lead-form-check_server.py"
echo 'И подключается в конфиге агента как stdio-сервер.'
