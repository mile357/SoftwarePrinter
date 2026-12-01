# Solutions & Institutional Memory (`docs/solutions/`)

Short, high-signal notes capturing solved gotchas, invariants, and architectural lessons in **<Project Name>**.

- **At session start**: Scan `INDEX.md` (generated via `python3 scripts/build_solution_index.py`) instead of opening every note.
- **Before adding a note**: Run the **4-way Stale-Knowledge Triage** (*Duplicate / Contradiction / Superseded / Complementary*) against existing notes in `INDEX.md`. Never keep contradictory notes active side by side.
- **Data-Classification Rule**: Never include credentials, API tokens, private LAN IPs/hostnames, personal names, machine-specific paths, or sensitive employer/family records.

---

## Template for New Notes (`docs/solutions/<slug>.md`)

```markdown
# <Short Descriptive Title>

- **Area**: <e.g., Data Model / Auth / Persistence / UI / Layout / Caching / Concurrency>
- **Date established**: <YYYY-MM-DD>
- **Status**: active *(or `superseded by <file>.md`)*
- **Confidence**: High *(or Medium / Low — brief evidence rationale)*
- **Trigger**: <1-line cue for INDEX.md: when a future session should open this note>
- **Key Files**: `<relative/path>`

## Symptom / Problem
What broke or could silently regress.

## Root Cause / Invariant
Why it happens and the exact rule to respect.

## Fix / Pattern to Follow
Concrete steps or code pattern to use going forward.
```

After adding or updating a note, refresh the index:

```bash
python3 scripts/build_solution_index.py docs/solutions
```
