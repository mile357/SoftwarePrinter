#!/usr/bin/env python3
"""
SoftwarePrinter — Zero-Dependency Baseline Mechanical Auditor

Copy into a project's `scripts/` directory and run before finishing changes:
    python3 scripts/audit_baseline.py [project_root]

Checks common recurring regressions automatically:
  1. Strict CSP: inline <script> blocks or inline on*= event attributes in HTML/JS
  2. SQLite FD hygiene: raw sqlite3.connect(...) outside a context-manager helper
  3. Asset-version parity: mismatched ?v=N / ASSET_VERSION / CACHE_NAME tokens
  4. blob: window.open trap: passing "noopener" to window.open (returns null by spec)
"""

from __future__ import annotations

import pathlib
import re
import sys

SKIP_DIRS = {
    ".git",
    "node_modules",
    "__pycache__",
    ".venv",
    "venv",
    "dist",
    "build",
    "tests",
}

INLINE_SCRIPT_RE = re.compile(r"<script(?![^>]*\bsrc=)[^>]*>", re.IGNORECASE)
INLINE_HANDLER_RE = re.compile(r"""\bon[a-z]{3,20}\s*=\s*["']""", re.IGNORECASE)
RAW_SQLITE_CONNECT_RE = re.compile(r"\bsqlite3\.connect\s*\(")
WINDOW_OPEN_NOOPENER_RE = re.compile(r"""window\.open\([^)]*noopener""", re.IGNORECASE)

QUERY_VER_RE = re.compile(r"""[?&]v=(\d+)""")
ASSET_VER_RE = re.compile(r"""(?:ASSET_VERSION|THEME_ASSET_VERSION)\s*=\s*["'](\d+)["']""")
SW_CACHE_VER_RE = re.compile(r"""CACHE_NAME\s*=\s*["'][^"']*?-v(\d+)["']""")


def iter_files(root: pathlib.Path, suffixes: tuple[str, ...]):
    for path in sorted(root.rglob("*")):
        if any(part in SKIP_DIRS for part in path.parts):
            continue
        if path.is_file() and path.suffix.lower() in suffixes:
            yield path


def check_csp(root: pathlib.Path) -> list[str]:
    issues: list[str] = []
    for path in iter_files(root, (".html", ".htm")):
        text = path.read_text(encoding="utf-8", errors="replace")
        rel = path.relative_to(root)
        for lineno, line in enumerate(text.splitlines(), 1):
            if INLINE_SCRIPT_RE.search(line):
                issues.append(f"[CSP] {rel}:{lineno} — inline <script> tag without src=")
            if INLINE_HANDLER_RE.search(line):
                issues.append(f"[CSP] {rel}:{lineno} — inline on*= event attribute")
    return issues


def check_sqlite_connect(root: pathlib.Path) -> list[str]:
    issues: list[str] = []
    for path in iter_files(root, (".py",)):
        if path.name == pathlib.Path(__file__).name:
            continue
        text = path.read_text(encoding="utf-8", errors="replace")
        rel = path.relative_to(root)
        lines = text.splitlines()
        connect_lines = [
            (i, line)
            for i, line in enumerate(lines, 1)
            if RAW_SQLITE_CONNECT_RE.search(line) and not line.lstrip().startswith("#")
        ]
        # Allow a single centralized _connect_db() / connect_db() helper per module
        if len(connect_lines) > 1:
            for lineno, _ in connect_lines:
                issues.append(
                    f"[SQLite] {rel}:{lineno} — multiple sqlite3.connect() calls; centralize in a closing @contextmanager helper"
                )
        elif len(connect_lines) == 1:
            lineno, line = connect_lines[0]
            if "with sqlite3.connect(" in line:
                issues.append(
                    f"[SQLite] {rel}:{lineno} — raw `with sqlite3.connect(...)` does not close the FD; wrap in a try/finally @contextmanager"
                )
    return issues


def check_asset_version_parity(root: pathlib.Path) -> list[str]:
    versions: dict[str, list[str]] = {}
    for path in iter_files(root, (".html", ".htm", ".js", ".mjs")):
        text = path.read_text(encoding="utf-8", errors="replace")
        rel = str(path.relative_to(root))
        for regex in (QUERY_VER_RE, ASSET_VER_RE, SW_CACHE_VER_RE):
            for match in regex.finditer(text):
                v = match.group(1)
                versions.setdefault(v, []).append(rel)
    if len(versions) > 1:
        summary = ", ".join(
            f"v{v} ({len(files)} refs in {sorted(set(files))[:3]})"
            for v, files in sorted(versions.items(), key=lambda kv: int(kv[0]))
        )
        return [f"[Cache] Asset version drift detected across files: {summary}"]
    return []


def check_window_open_noopener(root: pathlib.Path) -> list[str]:
    issues: list[str] = []
    for path in iter_files(root, (".js", ".mjs")):
        text = path.read_text(encoding="utf-8", errors="replace")
        rel = path.relative_to(root)
        for lineno, line in enumerate(text.splitlines(), 1):
            if WINDOW_OPEN_NOOPENER_RE.search(line):
                issues.append(
                    f"[Blob/Popup] {rel}:{lineno} — window.open(..., 'noopener') returns null by spec; use win = window.open(url, '_blank') then win.opener = null"
                )
    return issues


def main(argv: list[str]) -> int:
    root = pathlib.Path(argv[1]).resolve() if len(argv) > 1 else pathlib.Path.cwd()
    if not root.exists():
        print(f"Error: directory not found: {root}", file=sys.stderr)
        return 2

    issues: list[str] = []
    issues.extend(check_csp(root))
    issues.extend(check_sqlite_connect(root))
    issues.extend(check_asset_version_parity(root))
    issues.extend(check_window_open_noopener(root))

    if issues:
        print(f"SoftwarePrinter audit found {len(issues)} issue(s) in {root}:")
        for item in issues:
            print(f"  - {item}")
        return 1

    print(f"SoftwarePrinter baseline audit passed ({root}).")
    return 0


if __name__ == "__main__":
    raise SystemExit(main(sys.argv))
