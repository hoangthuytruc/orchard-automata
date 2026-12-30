# The personal agents map was never created

Date: 2026-12-02. A developer looked for `.orchard/agents.local.md` in an adopted project and it was not there.
The docs named the file in four places, and a project's agents map said "the model is set in
`.orchard/agents.local.md`", but no skill created it, there was no template, and nothing said what happens
without it. In practice both tiers ran on the session's model, so "strong" and "light" made no difference.

## Changed

| File | Change |
| --- | --- |
| `templates/agents.local.md` | New: the personal override, with the two Tiers rows to fill |
| `scripts/agents_map.py` | New: prints what a tier resolves to; exit 3 when no file sets it (the session's model is used); exit 1 when git tracks the personal file |
| `skills/adopt/SKILL.md` | Asks the two tier questions with the other questions; a new step writes the agents map and the personal file and keeps the personal file out of git |
| `roles/coordinator.md` | Resolves a tier with the script; says once when a tier is not set; never stops for it |
| `docs/scopes.md`, `docs/terms.md`, `templates/agents.md`, `AGENTS.md`, `adapters/claude-code/README.md` | The fallback rule, the term, and pointers to the template |

## Evidence

`scripts/selftest.py`, on a copy of `sample/Ledger`: 146 checks, all passed. The new cases, by name: "agents map:
the project file names both tiers -> exit 0"; "tiers that only point to the personal file -> exit 3, the session
model"; "a personal file still holding placeholders sets nothing"; "a personal row replaces the project row"; "the
tier without a personal row stays not set -> exit 3"; "a personal file git tracks -> exit 1"; "no agents map under
the root -> exit 2".

## Not verified

- `adopt` was not run end to end with the new step, so whether it asks the two tier questions and writes the file
  is not shown.
- No run has started an agent from a resolved tier.
