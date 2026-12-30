# Scenario gate: sources, decision rules and re-check

Used by `plan` in every mode: drafting scenarios for new work, and re-checking the existing scenarios of a feature
against their sources. Sections 1 and 2 hold for both; section 3 is the re-check. The reviewer reads sections 1 and 2 to
check a change against its sources (`$ORCHARD/references/code-standards.md`, part A); it reports and settles nothing. Drafting from scratch is in
`$ORCHARD/references/scenario-draft.md`. Writing the approved result into the knowledge base, the register template
and the checks are in `$ORCHARD/references/scenario-register.md`. The project's guides override anything here.

Words used here. A **source** is a spec, a design or a recorded decision, and a ticket where the profile ranks it as
a basis; code is read to learn today's behaviour and is not a source. A **requirement** is one thing a source says
the product must do. A **scenario** is one acceptance criterion written as an example, in the words a person sees.
Its **basis** is the source that justifies it. An **approved scenario** is one already in the knowledge base; a
**plan scenario** is one of the approved plan, and during a run the plan scenarios govern. A **recorded decision**
is a dated decision by the developer or the product owner, written in the register as `Team decision`.

## 1. Sources

External systems are optional source adapters. Read each source from the system the profile names, or from a file
the developer gives; never assume a particular tool exists. Record for every source what lets someone else open the
same thing: page id or path, version and date for a spec; key and status for a ticket; file, version and frame id
for a design; file and symbol for code.

| Source | Profile keys | How to read it | Standing |
| --- | --- | --- | --- |
| Spec | `spec_source` | The full text of each page, not a search excerpt. Start from the pages the feature file and the register cite, then check whether each page's version moved since the cited one. | **Current** specs are a basis. **Legacy** pages (an earlier product or release, pages the profile ranks as superseded) explain intent and are not a basis. |
| Ticket | `tracker` | The ticket with its comments when the description is thin. | Supports a spec: acceptance criteria product confirmed, a done bug that fixed a rule. Core default: a ticket alone is not a basis. It is one only when the profile's `source_ranking` says so (`ticket alone is a basis`). |
| Design | `design_source` | The **reference version** the profile pins. Without a pinned version, the live file, and say so. | A basis for labels, layout, visible controls and states. |
| Code and tests | none | Search or a code index. The feature's views, models and use cases; the tests bound to each scenario. | Never a basis. It shows today's behaviour, where tests bind, and who owns a behaviour (client, remote config or server). |
| Decisions | none | The plan files already accepted, and the register's "Team decisions" table. | A dated decision by the owner or product is the basis `Team decision`. |
| Server catalogue or real backend | `backend_environments` | The backend's error-code page first; a recorded fixture next; one probe against a test environment last, and only under the four rules in `$ORCHARD/references/test-strategy.md`, section 5. | Settles what the server does. Never assumed. |

**Reading a design.** Whatever the tool, four things are needed, and a design adapter provides them (for example
`$ORCHARD/scripts/sources/figma_frames.py`, an adapter for one design tool among others; its token comes from the
environment only):

- **List** the frames of a page or section.
- **Text** of each frame, plus the notes that sit outside frames (designers write rules there, sometimes in another
  language: translate and quote them). Hidden layers are skipped.
- **Render** each frame that decides something to a picture and look at it: a back button, a disabled state or
  which button is primary is visible only in the picture, not in the text.
- **Exists:** prove that every cited frame is in the reference version.

When the design source is a folder of exported files, the same four things are read from the files.

Short names used in plan rows: a spec page as a short code (`<ABC>`) defined once in the plan's source line; a
design frame as `D/<frame id>`.

## 2. Decision rules

### Conflicts: who settles

A conflict is two statements that cannot both hold for the same behaviour or the same file. The default is one
line: when neither side is your own unapproved work, stop and record both sides for the developer. Three laws say
why, and when an agent may act:

1. **What is approved is fixed.** The plan, with its scenarios, scope, split into work packages and locked files, changes only by the developer, who approved it. The project's rules change only by the developer. A source changes only by the product owner, and another system's values only by that system's owner.
2. **The agent's side gives way.** What is not yet approved is the agent's: the code and the tests its change touches, inside the files its package owns. When that is one side of a conflict, the agent changes it. **Code is never a requirement**: existing code shows current behaviour, it does not justify a scenario, and it never wins a conflict. This law is not leave to weaken a check, to change a locked file, or to work around another system.
3. **A written decision stands in for the person.** Where the person has already decided, in one of the four written decisions listed below, the agent applies that decision and records where it is written. Nothing else in writing counts, a recorded decision included. Where the person has not, the agent records both sides with where each comes from, and the person decides.

The written decisions an agent may apply, and nothing else in writing:

| Written decision | What it settles |
| --- | --- |
| A plan scenario | What the product does, for this run: code and tests that contradict it change |
| The profile's source ranking, when the team wrote one | Which source wins. Core has no opinion on it, and no step asks for one |
| A design choice the approved plan states with its reason | It overrides a core standard, never a project rule. The report names the deviation and proposes the change to the core standard |
| A project rule | It overrides a core standard |

A recorded decision is a source, not one of these. No written decision lets an agent weaken a check or change a
locked file. What the product should do is the product owner's to answer, and another system's value is its
owner's; both are reached through the developer.

### Rules for scenarios

Apply these alone. Ask the owner only when none settles the case.

1. **A scenario stays only when a current spec or the reference design requires it.** Check each Given, When and
   Then, and each Examples row: remove the unsupported clause or row inside a kept scenario.
2. **No source, but the app already has a sensible rule** (a length limit, a preselection, a safe order of two
   calls): propose it as a team decision. Until the owner confirms, it is "to confirm", not kept. With the
   confirmation it becomes `Team decision` with the date and the spec product must update.
3. **No source and no such rule** (inferred, legacy only, ticket only when tickets are not a basis): remove.
4. **Source against source** is a conflict like any other: both readings go to the owner ("Conflicts: who
   settles", law 3). Only when the team wrote a `source_ranking` in the profile does it decide, with the versions it
   pins: keep the scenario of the winner, retire those whose Given can no longer happen, and add "update page X" for
   product.
5. **Spec against design** is one such pair. A team that settles it by topic (for example the design on labels,
   layout and visible controls, the spec on behaviour and data rules) writes that in `source_ranking`. A recorded decision that
   disagrees with a spec or a design is flagged, with both sides, for the developer.
6. **Server-decided values** (lock counts, caps, waits, expiry, send limits) are not conflicts and not app rules.
7. **Owner of a behaviour:** server, client or remote config. A fix goes to its owner. No client copy of a server
   rule, no workaround.
8. **Errors and labels:** use the label and the error surface the spec or design names. Never invent a label; when
   none is named, describe the behaviour without one and list the gap for product.
9. **A scenario lives in the feature that owns its entry point.** Look for a duplicate in the other feature files
   before moving or adding one.
10. **Trust nothing stale.** Compare each scenario's title and steps with the file on disk when you write its row
    (files change during the work). A bound test whose name or body does not match the scenario is a finding.
11. **Product language** comes from the project's glossary or terms page. Scenarios use the words a person sees,
    never view, model, API or fixture names.
12. **A gate scenario is an outcome product would refuse to ship without.** A scenario that only checks that a
    control, a layout or a text is present is a design check or a unit test, even when a frame shows it. Never
    remove one for this reason alone: list it as "not a gate scenario, to confirm" and say where it belongs.
13. **A shared rule is proven once**, in the feature that owns the shared spec (a framework, a permission flow, a
    common component). Another feature gets a scenario only where it changes the rule.
14. **An end-to-end scenario stays whole.** Never split it to keep features apart. It lives where its entry
    point is (rule 9), and its test may use another feature's types to finish the flow.

In anything a person reads, give each reason in words. Never cite a rule of this file by number: the reader does
not have this file.

## 3. Re-check of existing scenarios

A re-check is `plan` with scenario changes only: no code changes, no work packages. A feature with no scenarios yet
is a draft (`$ORCHARD/references/scenario-draft.md`), not a re-check.

1. **Scope and inventory.** Write the feature's scope first: the entry points it owns, its spec pages and design
   pages, and what it leaves to another feature, by name. Then parse the feature file in the knowledge base
   (`knowledge_base`): id (`scenario_id_pattern`), title, rule, tags, bound tests. Read the register rows
   (`register`).
2. **Read the sources** (in parallel where the tools allow): every cited spec page at its current version, the
   tickets, the design pages as text, then renders of the deciding frames. Note what changed since the cited
   versions.
3. **Walk the scenarios.** For each one: find the clause or frame, quote it, set the basis, apply the rules. Keep a
   working table: id · verdict · basis · evidence · app today (file, symbol) · tests bound · note.
4. **Read the app** for each verdict that depends on it: what it does today, and whether a kept scenario is true.
   A kept scenario the app does not satisfy is an app change; a server gap is a backend change.
5. **Walk the sources the other way.** For each step, rule, alternative flow and error in the current specs, and
   each frame and state in the design: is there a scenario? A missing one is a proposed scenario with its basis.
   Note the density on the way: a requirement that three or more scenarios prove (likely duplicates), and a
   scenario that proves several unrelated requirements (too broad). These are flags for the owner, not verdicts.
6. **Write the plan file** from `$ORCHARD/templates/plan.md`, as mapped below, and run the coverage check
   (`$ORCHARD/references/scenario-register.md`, section 3).
7. **Ask** the collected questions together: the team decisions to confirm and the conflicts no rule settles.

### Where a re-check's results go in the plan file

The plan file is the only record of the re-check; there is no separate report. Every scenario id of the feature
file appears in section 5.

| Result | Plan section | How it is written |
| --- | --- | --- |
| Outcome: scenarios checked, confirmed, to remove, team decisions (to confirm), to add; app and backend changes; questions | Top part, "Scenarios" | Counts in one line, then the plain-words list |
| Scope | 1. Scope | This feature owns: entry points, spec pages, design pages. Out of scope: behaviour and the feature that owns it |
| Every requirement the current sources state | 2. Requirements | One line each with its quote, and the scenario or the reason for none |
| App must change; backend must change | 3. Design change, and 4. Impact | Today (file, symbol), change, owner |
| Each scenario's verdict | 5. Scenario changes | Change column: `Keep`, `Reword`, `Remove`, `Add`, `Team decision (decided <date>)`, `Team decision (to confirm)`, `Not a gate scenario (to confirm)`; with basis, evidence, kind and test (bound today, or to add and how) |
| Spec updates for product; conflicts no rule settles; team decisions to confirm | 6. Open questions | Question, options, recommended, what it blocks |
| Sources and method | Source line at the top of the working detail | Pages with id and version, tickets with status, design file, version and pages, backend probes, decisions with dates |

Every link is a full URL or a repository path. A re-check plan goes from `approved` straight to `accepted` once the
developer accepts it; `update-docs` then writes it into the knowledge base.
