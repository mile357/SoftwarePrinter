#!/usr/bin/env sh
# SoftwarePrinter — Optional Zero-Dependency Git Pre-Commit Hook
#
# Install in a project repo:
#   cp path/to/SoftwarePrinter/templates/pre-commit.sh .git/hooks/pre-commit
#   chmod +x .git/hooks/pre-commit
#
# Moves mechanical invariants out of probabilistic LLM attention into deterministic checks.

set -eu

# 1. Baseline mechanical audit (CSP, SQLite FD hygiene, asset parity, blob: noopener)
if [ -f "scripts/audit_baseline.py" ]; then
  python3 scripts/audit_baseline.py .
fi

# 2. Verify docs/solutions/INDEX.md is in sync when solution notes exist
if [ -f "scripts/build_solution_index.py" ] && [ -d "docs/solutions" ]; then
  python3 scripts/build_solution_index.py --check docs/solutions
fi

# 3. Verify SoftwarePrinter self-checks if running inside SoftwarePrinter itself
if [ -f "scripts/check_printer.py" ]; then
  python3 scripts/check_printer.py .
fi

# 4. Guard staged files against merge conflict markers and obvious secret tokens
STAGED_FILES=$(git diff --cached --name-only --diff-filter=ACM)
if [ -n "$STAGED_FILES" ]; then
  if git diff --cached -U0 | grep -E '^\+(<<<<<<<|=======|>>>>>>>)' >/dev/null 2>&1; then
    echo "[pre-commit] Merge conflict marker detected in staged changes." >&2
    exit 1
  fi
  if git diff --cached -U0 | grep -E '^\+.*(gh[pousr]_[A-Za-z0-9]{20,}|sk-(proj-)?[A-Za-z0-9_-]{20,}|AKIA[0-9A-Z]{16}|-----BEGIN (RSA |EC |OPENSSH )?PRIVATE KEY-----)' >/dev/null 2>&1; then
    echo "[pre-commit] Possible secret or private key detected in staged changes." >&2
    exit 1
  fi
fi
