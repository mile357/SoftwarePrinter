#!/usr/bin/env python3
"""
SoftwarePrinter — Zero-Dependency System Self-Validator

Run from the SoftwarePrinter repository root before finishing changes:
    python3 scripts/check_printer.py [repo_root]

Mechanically enforces:
  1. Boot Token Budget: PRINTER.md <= 700 words, AGENTS.md <= 120 words
  2. Portable & Pointer-Pure SKILL.md: only shared Agent Skills keys (name, description),
     name matches parent folder, concise description (<= 260 chars), lean body (<= 180 words),
     and explicit canonical spec link (core/ or evolution/) to prevent 2-hop summary drift
  3. Routing Completeness: every skill in skills/ and playbook in playbooks/
     is referenced in PRINTER.md
  4. Internal Markdown Link Integrity: relative links resolve to existing files/dirs
  5. Portability & Secret Hygiene: no machine-specific user paths or live secret tokens
"""

from __future__ import annotations

import pathlib
import re
import sys

SKIP_DIRS = {".git", "__pycache__", ".venv", "venv", "node_modules"}

PRINTER_MAX_WORDS = 700
AGENTS_MAX_WORDS = 120
SKILL_MAX_WORDS = 180
SKILL_DESC_MAX_CHARS = 260
ALLOWED_SKILL_KEYS = {"name", "description"}

FENCED_BLOCK_RE = re.compile(r"```[\s\S]*?```")
MD_LINK_RE = re.compile(r"(?<!!)\[[^\]]+\]\(([^)\s]+)(?:\s+\"[^\"]*\")?\)")

MACHINE_PATH_RE = re.compile(
    r"(?:/Users/[A-Za-z0-9_.-]+/|/home/[A-Za-z0-9_.-]+/|C:\\Users\\[A-Za-z0-9_.-]+\\)"
)
SECRET_PATTERNS = (
    ("GitHub token", re.compile(r"\bgh[pousr]_[A-Za-z0-9]{20,}\b")),
    ("OpenAI/API key", re.compile(r"\bsk-(?:proj-)?[A-Za-z0-9_-]{20,}\b")),
    ("AWS access key", re.compile(r"\bAKIA[0-9A-Z]{16}\b")),
    ("Private key block", re.compile(r"-----BEGIN (?:RSA |EC |OPENSSH )?PRIVATE KEY-----")),
)


def iter_markdown(root: pathlib.Path):
    for path in sorted(root.rglob("*.md")):
        if any(part in SKIP_DIRS for part in path.parts):
            continue
        yield path


def count_words(path: pathlib.Path) -> int:
    return len(path.read_text(encoding="utf-8").split())


def check_boot_budget(root: pathlib.Path) -> tuple[list[str], str]:
    issues: list[str] = []
    printer_path = root / "PRINTER.md"
    agents_path = root / "AGENTS.md"
    if not printer_path.is_file():
        return (["[Boot] Missing PRINTER.md"], "")
    if not agents_path.is_file():
        return (["[Boot] Missing AGENTS.md"], "")

    printer_words = count_words(printer_path)
    agents_words = count_words(agents_path)
    total_words = printer_words + agents_words
    est_tokens = int(total_words * 1.32)

    if printer_words > PRINTER_MAX_WORDS:
        issues.append(
            f"[Boot] PRINTER.md is {printer_words} words (budget <= {PRINTER_MAX_WORDS})"
        )
    if agents_words > AGENTS_MAX_WORDS:
        issues.append(
            f"[Boot] AGENTS.md is {agents_words} words (budget <= {AGENTS_MAX_WORDS})"
        )

    summary = (
        f"Boot payload: AGENTS.md ({agents_words}w) + PRINTER.md ({printer_words}w) "
        f"= {total_words} words (~{est_tokens} tokens)"
    )
    return issues, summary


def parse_frontmatter(text: str) -> tuple[dict[str, str] | None, str | None]:
    lines = text.splitlines()
    if not lines or lines[0].strip() != "---":
        return None, "missing opening '---' YAML frontmatter"
    end_idx = None
    for i in range(1, len(lines)):
        if lines[i].strip() == "---":
            end_idx = i
            break
    if end_idx is None:
        return None, "missing closing '---' YAML frontmatter"

    data: dict[str, str] = {}
    for line in lines[1:end_idx]:
        stripped = line.strip()
        if not stripped or stripped.startswith("#"):
            continue
        if ":" not in stripped:
            return None, f"malformed frontmatter line: {stripped!r}"
        key, val = stripped.split(":", 1)
        key = key.strip()
        val = val.strip()
        if len(val) >= 2 and val[0] == val[-1] and val[0] in ('"', "'"):
            val = val[1:-1]
        data[key] = val
    return data, None


def check_skills(root: pathlib.Path) -> list[str]:
    issues: list[str] = []
    skills_dir = root / "skills"
    if not skills_dir.is_dir():
        return ["[Skills] Missing skills/ directory"]

    skill_folders = sorted(p for p in skills_dir.iterdir() if p.is_dir())
    if not skill_folders:
        return ["[Skills] No skill folders found under skills/"]

    for folder in skill_folders:
        skill_md = folder / "SKILL.md"
        rel = skill_md.relative_to(root)
        if not skill_md.is_file():
            issues.append(f"[Skills] Missing {rel}")
            continue
        text = skill_md.read_text(encoding="utf-8")
        fm, err = parse_frontmatter(text)
        if err or fm is None:
            issues.append(f"[Skills] {rel}: {err}")
            continue
        extra_keys = set(fm.keys()) - ALLOWED_SKILL_KEYS
        missing_keys = ALLOWED_SKILL_KEYS - set(fm.keys())
        if extra_keys:
            issues.append(
                f"[Skills] {rel}: non-portable frontmatter keys {sorted(extra_keys)} "
                f"(allowed: {sorted(ALLOWED_SKILL_KEYS)})"
            )
        if missing_keys:
            issues.append(f"[Skills] {rel}: missing required keys {sorted(missing_keys)}")
        if fm.get("name") and fm["name"] != folder.name:
            issues.append(
                f"[Skills] {rel}: frontmatter name {fm['name']!r} != folder {folder.name!r}"
            )
        desc = fm.get("description", "")
        if not desc:
            issues.append(f"[Skills] {rel}: empty description")
        elif len(desc) > SKILL_DESC_MAX_CHARS:
            issues.append(
                f"[Skills] {rel}: description is {len(desc)} chars (budget <= {SKILL_DESC_MAX_CHARS})"
            )
        word_count = len(text.split())
        if word_count > SKILL_MAX_WORDS:
            issues.append(
                f"[Skills] {rel}: {word_count} words (budget <= {SKILL_MAX_WORDS} to keep skills pointer-pure)"
            )
        if "../../core/" not in text and "../../evolution/" not in text:
            issues.append(
                f"[Skills] {rel}: missing explicit link to canonical spec in core/ or evolution/"
            )
    return issues


def check_routing_completeness(root: pathlib.Path) -> list[str]:
    issues: list[str] = []
    printer_path = root / "PRINTER.md"
    if not printer_path.is_file():
        return []
    printer_text = printer_path.read_text(encoding="utf-8")

    skills_dir = root / "skills"
    if skills_dir.is_dir():
        for folder in sorted(p for p in skills_dir.iterdir() if p.is_dir()):
            expected = f"skills/{folder.name}/SKILL.md"
            if expected not in printer_text:
                issues.append(f"[Routing] PRINTER.md does not reference {expected}")

    playbooks_dir = root / "playbooks"
    if playbooks_dir.is_dir():
        for pb in sorted(playbooks_dir.glob("*.md")):
            expected = f"playbooks/{pb.name}"
            if expected not in printer_text:
                issues.append(f"[Routing] PRINTER.md does not reference {expected}")

    return issues


def check_links(root: pathlib.Path) -> list[str]:
    issues: list[str] = []
    for path in iter_markdown(root):
        text = path.read_text(encoding="utf-8")
        cleaned = FENCED_BLOCK_RE.sub("", text)
        rel = path.relative_to(root)
        for lineno, line in enumerate(cleaned.splitlines(), 1):
            # Ignore links that are themselves wrapped inside backticks (e.g., `[a](b)`),
            # while still checking real links whose label uses inline code (e.g., [`a`](b)).
            masked = re.sub(r"`[^`\n]*\[[^\]]+\]\([^)\s]+\)[^`\n]*`", "", line)
            for match in MD_LINK_RE.finditer(masked):
                target = match.group(1)
                if target.startswith(("http://", "https://", "mailto:", "#")):
                    continue
                target_no_anchor = target.split("#", 1)[0]
                if not target_no_anchor:
                    continue
                resolved = (path.parent / target_no_anchor).resolve()
                if not resolved.exists():
                    issues.append(f"[Link] {rel}:{lineno} -> broken relative link {target!r}")
    return issues


def check_hygiene(root: pathlib.Path) -> list[str]:
    issues: list[str] = []
    self_path = pathlib.Path(__file__).resolve()
    for path in sorted(root.rglob("*")):
        if any(part in SKIP_DIRS for part in path.parts):
            continue
        if not path.is_file() or path.resolve() == self_path:
            continue
        if path.suffix.lower() not in (".md", ".py", ".sh", ".json", ".yaml", ".yml"):
            continue
        text = path.read_text(encoding="utf-8", errors="replace")
        rel = path.relative_to(root)
        for lineno, line in enumerate(text.splitlines(), 1):
            if MACHINE_PATH_RE.search(line):
                issues.append(f"[Hygiene] {rel}:{lineno} — machine-specific user path detected")
            for label, regex in SECRET_PATTERNS:
                if regex.search(line):
                    issues.append(f"[Hygiene] {rel}:{lineno} — possible {label} detected")
    return issues


def main(argv: list[str]) -> int:
    root = pathlib.Path(argv[1]).resolve() if len(argv) > 1 else pathlib.Path.cwd()
    if not root.is_dir():
        print(f"Error: directory not found: {root}", file=sys.stderr)
        return 2

    issues: list[str] = []
    boot_issues, boot_summary = check_boot_budget(root)
    issues.extend(boot_issues)
    issues.extend(check_skills(root))
    issues.extend(check_routing_completeness(root))
    issues.extend(check_links(root))
    issues.extend(check_hygiene(root))

    if boot_summary:
        print(boot_summary)

    if issues:
        print(f"SoftwarePrinter check found {len(issues)} issue(s) in {root}:")
        for item in issues:
            print(f"  - {item}")
        return 1

    print(f"SoftwarePrinter check passed ({root}).")
    return 0


if __name__ == "__main__":
    raise SystemExit(main(sys.argv))
