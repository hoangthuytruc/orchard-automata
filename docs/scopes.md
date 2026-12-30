# Scope levels: where each thing lives

A scope level is the home of a fact: the narrowest place where it is true for everyone who reads it. It is not the scope of a change, which is what one plan will and will not change.

| Scope level | Home | Holds | Must not hold |
| --- | --- | --- | --- |
| Model | `orchard-automata/docs/` | The principle, the workflow model, these levels. Platform-neutral | Anything about one platform, tool or project |
| Core | `orchard-automata/skills`, `references`, `scripts`, `roles`, `templates`, `workflows`, `evals` | Generic iOS rules, skill procedures, check scripts, role briefs, shipped workflows | Project names, absolute paths, ticket keys, model names, tokens |
| Sample | `orchard-automata/sample/Ledger/` | A small generic project with its own `.orchard/`, a fake ticket, spec and design, and seeded defects | Any rule; anything from a real project |
| Project | `.orchard/` in the project repository, linked from its `AGENTS.md` | Project profile, review rules, workflow copies, the default agents map | Generic rules already in core; personal settings |
| Task | `.orchard/runs/`, or the folders the profile names; out of git | The plan, the report and their evidence (check records, screenshots, recordings); the lock snapshot | Rules of any kind |
| Personal | The developer's machine | Personal agents map, model choice, tokens, run log | Anything a teammate needs |
| External | Tracker, wiki, design tool | Specs and designs, read-only | Agent writes |

**Routing.** True for every iOS project: core. True for one project: its profile. True for one task: its plan. A preference: personal. `scripts/leak_check.py` fails when core holds what only a narrower level may hold.

The project profile and the agents map are described in their templates: [`project-profile.md`](../templates/project-profile.md), [`agents.md`](../templates/agents.md) and [`agents.local.md`](../templates/agents.local.md).
