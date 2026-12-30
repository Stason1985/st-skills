#!/usr/bin/env python3
"""Мини-парсер YAML (только стандартная библиотека).

Поддерживает подмножество, которое используется в репозитории:
  * отображения «key: value» и вложенные отображения по отступу;
  * списки «- item» (строки, числа, булевы);
  * инлайн-списки «[a, b, c]»;
  * кавычки ' и ", комментарии «#» в конце строки.

Модуль служебный: используется инструментами из tools/.
"""
from __future__ import annotations

import re
from typing import Any


class YamlError(Exception):
    """Некорректный YAML."""


def _strip_comment(line: str) -> str:
    out = []
    quote = None
    for i, ch in enumerate(line):
        if quote:
            out.append(ch)
            if ch == quote:
                quote = None
            continue
        if ch in "\"'":
            quote = ch
            out.append(ch)
            continue
        if ch == "#" and (i == 0 or line[i - 1] in " \t"):
            break
        out.append(ch)
    return "".join(out).rstrip()


def _scalar(text: str) -> Any:
    text = text.strip()
    if not text:
        return ""
    if text.startswith("[") and text.endswith("]"):
        inner = text[1:-1].strip()
        if not inner:
            return []
        return [_scalar(p) for p in _split_inline(inner)]
    if text == "{}":
        return {}
    if text.startswith("{") and text.endswith("}"):
        out: dict[str, Any] = {}
        for part in _split_inline(text[1:-1]):
            k, _, v = part.partition(":")
            out[k.strip().strip("\"'")] = _scalar(v)
        return out
    if len(text) >= 2 and text[0] == text[-1] and text[0] in "\"'":
        return text[1:-1]
    low = text.lower()
    if low in ("true", "yes"):
        return True
    if low in ("false", "no"):
        return False
    if low in ("null", "~", "none"):
        return None
    if re.fullmatch(r"-?\d+", text):
        return int(text)
    if re.fullmatch(r"-?\d+\.\d+", text):
        return float(text)
    return text


def _split_inline(text: str) -> list[str]:
    parts, buf, quote, depth = [], [], None, 0
    for ch in text:
        if quote:
            buf.append(ch)
            if ch == quote:
                quote = None
            continue
        if ch in "\"'":
            quote = ch
            buf.append(ch)
            continue
        if ch in "[{":
            depth += 1
        elif ch in "]}":
            depth -= 1
        if ch == "," and depth == 0:
            parts.append("".join(buf))
            buf = []
            continue
        buf.append(ch)
    if "".join(buf).strip():
        parts.append("".join(buf))
    return [p.strip() for p in parts]


def _lines(text: str) -> list[tuple[int, str]]:
    out = []
    for raw in text.splitlines():
        line = _strip_comment(raw.replace("\t", "    "))
        if not line.strip():
            continue
        indent = len(line) - len(line.lstrip(" "))
        out.append((indent, line.strip()))
    return out


def _parse_block(lines: list[tuple[int, str]], pos: int, indent: int) -> tuple[Any, int]:
    if pos >= len(lines):
        return None, pos
    if lines[pos][1].startswith("- "):
        return _parse_list(lines, pos, indent)
    if lines[pos][1] == "-":
        return _parse_list(lines, pos, indent)
    return _parse_map(lines, pos, indent)


def _parse_list(lines: list[tuple[int, str]], pos: int, indent: int) -> tuple[list, int]:
    items: list[Any] = []
    while pos < len(lines):
        ind, content = lines[pos]
        if ind < indent or not (content == "-" or content.startswith("- ")):
            break
        if ind > indent:
            break
        rest = content[1:].strip()
        pos += 1
        if not rest:
            if pos < len(lines) and lines[pos][0] > indent:
                value, pos = _parse_block(lines, pos, lines[pos][0])
                items.append(value)
            else:
                items.append(None)
            continue
        if ":" in rest and not rest.startswith(("\"", "'")) and re.match(r"^[\w.\-]+\s*:", rest):
            # элемент-словарь: разбираем как отображение с виртуальным отступом
            sub_lines = [(indent + 2, rest)]
            start = pos
            while pos < len(lines) and lines[pos][0] > indent:
                sub_lines.append(lines[pos])
                pos += 1
            value, _ = _parse_map(sub_lines, 0, indent + 2)
            items.append(value)
            continue
        items.append(_scalar(rest))
    return items, pos


def _parse_map(lines: list[tuple[int, str]], pos: int, indent: int) -> tuple[dict, int]:
    data: dict[str, Any] = {}
    while pos < len(lines):
        ind, content = lines[pos]
        if ind < indent:
            break
        if ind > indent:
            pos += 1
            continue
        if content.startswith("- "):
            break
        if ":" not in content:
            raise YamlError(f"неожиданная строка YAML: {content!r}")
        key, _, rest = content.partition(":")
        key = key.strip().strip("\"'")
        rest = rest.strip()
        pos += 1
        if rest:
            data[key] = _scalar(rest)
            continue
        if pos < len(lines) and lines[pos][0] > indent:
            value, pos = _parse_block(lines, pos, lines[pos][0])
            data[key] = value
        elif pos < len(lines) and lines[pos][0] == indent and lines[pos][1].startswith("- "):
            value, pos = _parse_list(lines, pos, indent)
            data[key] = value
        else:
            data[key] = None
    return data, pos


def load(text: str) -> Any:
    """Разобрать YAML-текст."""
    lines = _lines(text)
    if not lines:
        return {}
    value, _ = _parse_block(lines, 0, lines[0][0])
    return value


def load_path(path) -> Any:
    from pathlib import Path

    p = Path(path)
    return load(p.read_text(encoding="utf-8"))
