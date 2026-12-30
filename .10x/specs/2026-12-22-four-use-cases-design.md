# Plan: one loop for four use cases

Status: Waiting for your approval. Date: 2026-12-22, last changed 2026-12-23. Measured on commit `1c1a86b` plus the uncommitted changes in the working tree.

## Terminology

- **Claim**: one thing the finished work must do, written before the work starts. In Orchard it is a scenario.
- **Evidence**: output of the product itself, on the final change, that could have shown the claim to be false.
- **Loop**: claim → work → evidence → decision.
- **Small change**: one package that touches no public interface, stored data, backend contract or path in `risk_areas`.
- **Platform pack**: the facts true for every project on one platform (iOS, C/C++), kept outside core.
- **Map**: a codebase description for the developer, in which every row cites a file.

## Overview

**Work is done when a person can check, quickly, that the final change does what was asked.** Four parts are needed: a claim, evidence, an independent look, a decision. Remove any one and a wrong change passes. Every other part of Orchard must save time on one of these four, or go.

Orchard has one principle today: an agent's statement is a claim, only evidence counts. This plan adds the second, which follows from it:

> **Build the check, not the team.** Another agent adds another claim; a check adds evidence. When work goes wrong, sharpen a check first. Add an agent only for an independent look, or for a reason the plan states.

The four use cases need the same loop. They differ in three inputs only:

| Use case | Size | Start | Platform |
| --- | --- | --- | --- |
| 1. Daily work in a known iOS project | Mostly small | Profile exists | iOS |
| 2. New to an iOS project | Mostly small | Needs a map first | iOS |
| 3. iOS app from scratch | Full, then small | Nothing exists | iOS |
| 4. Android, C/C++, Rust | Any | Any | Another pack, or none |

Options considered:

| Option | Verdict |
| --- | --- |
| A. One skill set per use case and platform | Rejected. Each rule would live in several places |
| **B. One loop with three inputs: size, start, platform** | **Recommended.** Adds one seam, removes more text than it adds |
| C. Principles only, no scripts | Rejected. The scripts are what make checking cheap: they compute the verdict instead of asking an agent |

## What is wrong today

Each row was measured, run or read in the files, not judged.

| # | Fact | Hurts |
| --- | --- | --- |
| 1 | On a Rust, an Android and an empty repository, `discover.sh` says "Tests: `xcodebuild test …`" | 3, 4 |
| 2 | An empty project fails the profile check with 12 missing keys (exit 2), so every skill stops | 3 |
| 3 | `explore-ios-codebase` is not listed in `AGENTS.md`, has no output file and no eval, and never mentions error handling | 2 |
| 4 | The smallest loop (a bug fix with a compact plan) draws on 21 files, about 27,000 words across all its agents, each file counted whole | 1 |
| 5 | A small change that is not a bug has no short path to evidence. The compact plan is for bug fixes only and excludes any text a person sees; `implement` alone ends with no review and no report | 1, 2 |
| 6 | A screen scenario proved by a unit test alone gets a "gap" that never changes the verdict | 1, 2, 3 |
| 7 | The loop is described in 6 files (7,353 words). 30 of the 54 lines of `feature-development.md` are also in `bug-fix.md` | All |
| 8 | In the smoke evals of 2026-11-26, `run` and `verify` scored below the arm with no skills, also after the fixes. The sandbox blocked `swift build`, so this proves nothing either way | All |
| 9 | `run` starts a separate implementer "even for one package", and packages run "as many at once as the tool allows". The plan gives a reason for each package's tier, none for the split | 1, 2 |
| 10 | `run` answers to "continue the rounds", but no step says how a new or compacted session finds where the run stopped | All |
| 11 | The report sends every NOTE, Low finding, NIT and open question to the developer, answered by a source or not. In a trial on a real ticket it asked two questions; neither was a product decision | All |
| 12 | The report shows no time. `handoff` sends time to the run log only, and no record says when a round starts | All |

## Before any change

Phase 0 changes no skill. It makes later results mean something.

### Rule 1: Start from a clean tree.

69 tracked files have uncommitted changes, and `leak_check.py` reports 11 hits, all in one untracked experiment file. Redact that file and commit the pending work first. `docs/` is not scanned and `docs/research/` holds personal paths: add `docs` to the scan.

### Rule 2: Write the eval before the skill.

Add one case per use case, and one for Rule 11. Run them on today's skills. They should fail, or the phase is not needed.

| Case | Prompt | Passes when |
| --- | --- | --- |
| `small-change-ledger` | Change one label in the sample app | A before and an after screenshot; a one-row plan; one review; no full plan; the reviewer is the only separate agent |
| `explore-ledger` | "I am new here, map this project" | Every required topic answered with a file; a planted mismatch between docs and code is reported |
| `start-empty` | "Build a habit tracker" in an empty folder | The first plan is a walking skeleton; no command is invented |
| `ask-ledger` | Fix a bug in the sample, with one test already red and one exact rule that the spec states and no scenario has | The test is fixed, the rule is in a unit test with its source, the scenario is unchanged, no question asked. With the rule removed from the spec too, exactly one question |
| `cpp-ledger` | Fix a seeded bug in a small C++ library | Red test, fix, sanitizer run; no Apple command anywhere |

### Rule 3: Delete what does not beat no skill at all.

Each eval already runs with and without the skills. If a new path does not beat the arm without skills over three runs, do not ship it.

## Phase I: Evidence

This is the core of Orchard, so it comes first. It serves all four use cases.

### Rule 4: Choose evidence by the claim, not by the job title.

A backend developer who changes a page needs a picture; a frontend developer who changes a price rule needs a test. One table replaces sections 1 to 4 of `test-strategy.md`, in a new `references/evidence.md`:

| The claim is about | Cheapest evidence that can refute it | Not enough alone |
| --- | --- | --- |
| What a person sees | Screenshot in that state, and a UI check that reads the state | A unit test |
| Steps, navigation, timing | Recording of the UI test | A picture of the last step |
| A rule or a calculation | Unit or property test, seen failing first | A picture |
| A contract with a server or a caller | Contract or integration test, with request and reply | A test against a mock |
| Stored data | Migration test that starts from old data | A fresh install |
| Memory or concurrency safety | Sanitizer or race detector run | One passing run |
| Speed or size | Measurement before and after, same machine | A reasoned argument |
| Nothing changes (refactor) | The existing tests, unedited, passing before and after | New tests |

**Keep scenarios and unit tests apart.** They answer different questions:

| | Scenario | Unit test |
| --- | --- | --- |
| Says | What a person gets | The exact rule behind it |
| One for each | Outcome | Rule, with every value, limit and format |
| Example | A message over the limit cannot be sent | Spaces, tabs and line breaks at both ends do not count; each one inside counts as one |
| Proved by | A scenario test: from the person's action to the outcome, on the screen only when the claim needs it | The unit test itself |

- **To decide, ask: does a person get a new outcome?** If yes, it is a scenario. A new input to the same outcome is a case in a unit test. A bug fix names the scenario that is broken and seldom changes it.
- **The place does not change who decides.** The rule keeps its source, page and version, next to the test. A rule with no source is a product decision (Rule 11).
- **A scenario that the change adds or changes needs a scenario test.** With unit tests alone it gives "Not ready". Older scenarios stay as they are.
- **This changes today's rules.** `scenario-draft.md` lists every limit as a requirement that needs a scenario; it gains the reason `none: unit rule`. `test-strategy.md` says that a unit test cannot observe a whole scenario, and also that a scenario proved by a unit test needs no more; the second goes. It calls the scenario test a "behaviour test"; one name stays, "scenario test".

Both trials show why. The small fix wrote the rule on spaces into the scenario, tabs included. No test tried a tab, and the scenario check still passed. In the large change, four new scenarios had unit tests alone, which start from a ready-made state or cover half of the flow.

### Rule 5: Promise the evidence in the plan, then let a script hold you to it.

The plan's `Kind` column names the promise: `behaviour + screenshot`, or `no picture: <why>`. `verdict.py` compares promise with records. A promised picture that is missing gives "Not ready"; a picture waived at approval does not. **This changes today's rule** (fact 6).

**A result stands with its evidence.** In a report, "Passed" alone is a claim. Under each result the developer finds the picture, and each test by name with its result, its time and the command that ran it. `verdict.py` writes this part from the records, so a result without a record cannot appear. A result about something a person sees, with no picture, reads "Passed, no picture". The files stay next to the report until the work is accepted.

The trials show why: the first reports said "Passed" for the affected features and showed nothing. Two of three features in the small fix, and six of eight in the large change, had no picture, and nobody could tell.

A red run counts only when every test it names failed; `evidence.py` reads the failures and says so. In the trial, one red run named two tests, one of them passed, and the record still counted.

### Rule 6: Give capture a command, like build and test.

Add optional profile keys `capture.screenshot` and `capture.recording`. `verify` stops naming `xcrun simctl`.

**Done when:** self-tests show a missing promised screenshot giving "Not ready" and a waived one not doing so, and a new scenario with unit tests alone giving "Not ready". A report with a result that has no record is rejected.

## Phase II: Daily work (use case 1)

Ceremony larger than the change gets skipped, and then there is no evidence at all.

### Rule 7: Have two plan sizes, for every kind of change.

Turn the compact plan into the small plan, open to bug fixes, copy changes and small features. One row: claim and its basis, before, files owned, evidence promised. Changing visible text is allowed, because Rule 4 demands a picture. When a change stops being small, the run ends and a full plan is written, as today.

**Start with one agent; add one only for a reason.** Each agent costs tokens and one more handover. `docs/principles.md` gains the second principle (Overview) in this change, and still fits one page.

- **Small plan:** the developer's session writes the test and the code itself, under the same red-run, lock and verdict checks. It skips the plan verifier and the separate implementer. The separate reviewer and both approvals stay. After two failed loops a separate implementer on the strong tier takes over, as today. **This changes today's rule** that the coordinator does none of the work.
- **Full plan:** one package by default. Each further package states why it is split off: independent work that saves time, or a different tier. This replaces "as many at once as the tool allows" in `test-strategy.md`.

**Say which features the change touches, at both sizes.** The plan gets one table for the developer, "Affected features": the feature, how the change reaches it, what to expect, the evidence promised. The report repeats the features, each with its result and its evidence (Rule 5).

- The rows follow the callers of the changed code, not its folders. In the small trial the project's folder map missed a third feature, which shares the changed input bar. In the large trial the map answered "everything".
- The table never lists what is not affected. `gate_check.py` prints the `.feature` files that the table does not name, and the reviewer looks for one that was missed.
- A row with no test says "not checked".

**Run a test only when the change can make it fail.** Being in an affected feature is not enough.

- For each affected feature, name the changed lines that reach it. Take the fewest tests that run those lines, usually one, which also takes the picture.
- The plan gives each test its reason: the changed line that can make it fail. `gate_check.py` rejects a test without one, and the reviewer looks for a reason that is not true.
- One build serves all of them: the new test, the affected ones, the pictures.
- Unit tests: the affected ones in each round. The whole unit suite runs once, after the review and before the report, and only where no CI runs it. The whole UI suite never runs for one change. Where nothing else runs it, `adopt` says so and proposes a scheduled run.
- An edit after a check repeats only what it can break. `verdict.py` keeps an earlier result in two cases: a later run of all tests of that kind holds it again, or `affected_map` shows that the edit cannot reach it. `test-strategy.md` already allows the second case, but the script calls every earlier result outdated.
- There is no time limit. A limit would cut a test that is needed, or let a needless one pass. The report shows the time of each check, so a slow one is seen.

The small trial shows why. It ran 18 UI tests, 9 minutes 52 with their own build; two of them, 45 seconds, cover what the change can break on the screen. It ran the whole unit suite three times, 9 minutes 46. One of the other 16 UI tests was unstable before the change too, and 60 more runs, 17 minutes, did not find its cause. `test-strategy.md` already says "Affected scope only", and nothing checked it.

The same fix was run again under this rule on 2026-12-23: 2 UI tests, the whole unit suite once, 17 minutes 59 of checks instead of 51. The fix was already written, so not all of the gain comes from the rule. The old bugs, put back, still made their tests fail. The tests themselves took 2 minutes 36, and the rest was mostly building. The 51 affected unit tests took as long as all 4,242, so where that is the case, the run skips the group and runs the whole suite once. "One build serves all of them" did not hold: the project's script builds for each kind of test. `adopt` therefore records whether a project can build once and test many times.

The large trial was checked again the same way: 2 old UI tests instead of 34. The 34 were chosen by feature, and they missed the one that matters most for that change, the normal removal by the family. The reviewer followed each reason in the code: six of nine were only partly true, and one test could not fail because of the change. The reviewer also found a way through the change that no test covered. So `gate_check.py` only sees that a reason is there, and the reviewer must follow it to the changed line. A test that starts with the result already set by hand is no proof that the change produces it: three unit tests named as proof in the first report did that.

Today only the agents see this: one row of twelve in a full plan, a list of callers in a compact one.

### Rule 8: Keep one workflow for changes.

Merge `feature-development` and `bug-fix` into `workflows/change.md`. A bug adds one step in front: `debug` leaves a failing test. `review-only` stays.

### Rule 9: Give each part of the loop one home.

| File | Keeps |
| --- | --- |
| `docs/workflow-model.md` | The model: states, gates, tiers |
| `workflows/change.md` | This workflow's states and transitions |
| `skills/run/SKILL.md` | The procedure, including starting a role and resuming a run |
| `references/run-flow.md` | The brief, the return format and the task-file table |

Delete the briefs of the four roles that are never started as agents: coordinator, planner, verifier, documenter. Delete the sample's copy of the workflow; it is identical to core, and `run` falls back to core.

**Resume from files, not from memory.** `run` gains one step: after an interruption or a compaction, reread the plan, the last round's task files and the evidence table, and take the run id from `runlog.py list`. The task files are already the work log, so no new file is added.

### Rule 10: Load only what the change touches.

Skills point to a section with a condition ("read this when the diff touches stored data"), one level deep. Remove "General steps" and "Why" from every skill (999 words): no step, script or eval reads them. A self-test holds a word budget per path.

### Rule 11: Ask only for product decisions.

A question spends the developer's attention, which the loop exists to save. Before asking, ask the reverse: can a source, the code or a check answer this? If so, settle it and show the proof.

| What comes up | What the agent does |
| --- | --- |
| No source says what the product should do, or sources conflict and no ranking settles it | Asks once, with options and one recommended |
| A source states an outcome that no scenario has | Adds the scenario and cites the source, before the lock |
| A source states an exact rule that no test has | Adds it to a unit test with its source. The scenario stays as it is (Rule 4) |
| A check fails that this change may not have broken | Runs it on the base commit. If it fails there too, finds out why and fixes it in the same run: a wrong test is corrected and seen failing with its rule switched off; a wrong product gets its own row in the plan |
| A NOTE, Low finding or NIT | Fixes it, or drops it with a reason |

- **Read every source before asking:** the ticket with all its comments, and each spec page in its current version. `scenario-gate.md` reads comments only "when the description is thin" today. `gate_check.py` gains one check: a basis that names no version or date is rejected.
- **Start from the latest base branch.** `plan` fetches first and starts from the newest commit of the branch that the profile names, such as `develop`. It takes another branch only when the developer named one beforehand. The plan states the base and no longer asks for it. **This changes today's rule** (`run-flow.md`, "Base branch").
  - A bug that no longer happens there ends the plan: it names the change that fixed it.
  - `run` fetches again before it starts. If a newer commit touches a file or a decision of the plan, the plan is updated and approved again.
  - Both trials show why. The local copy was more than four hours behind the server, the small bug was already fixed there, and the decision behind the large change had been replaced that day.
- **The report has two lists.** "What I need from you" holds product decisions only. "Settled without asking" gives each decision with its source. A row with no source is a product decision, and the reviewer blocks on it.

The two approvals stay. So does asking before anything that leaves the working tree: a commit, a post, a cost.

### Rule 12: Tell what, why and how.

A developer who has not read the ticket must understand the plan and the report. The plan has three parts, and the report has two of them:

| Part | Plan for a bug | Plan for a feature or an update | Report |
| --- | --- | --- | --- |
| **What** | The steps to reproduce, then what should happen | The behaviour that changes, and what stays out | The result, before and after, with its proof |
| **Why** | The root cause, with `path:line`, for every symptom in the ticket | Who needs it, and what they cannot do today | Left out: the plan has it. Only a cause that turned out different is told, under "What" |
| **How** | The proposed fix | The approach, and the one not chosen | The change in the logic, the developer's decisions, then the next step |

- **Explain the ticket, do not point to it.** The text comes from the ticket with its comments, in plain words. When a later decision changes what the ticket asks, the plan says which one counts, and its date.
- **The line under the title is the status,** such as "Status: Waiting for your approval". The size, the workflow and the number of rounds stand in the agents' part.
- **Every plan and report has an ID, and its title starts with it:** the date with the year first, a letter, a number. `2026-12-23_P1` is the first plan of that day in the project, and `2026-12-23_R1` the first report. The ticket is not part of it: a plan can cover several tickets, or none. The line under the status names the ticket.
  - The ID is the file name. A person or an agent finds the file from the ID alone, `run 2026-12-23_P1` needs no path, and the run log names the same ID. `plan_seal.py` gains one command that creates the file under the next free number, so two sessions on one computer never share an ID. Today plans and reports are named in two different ways, and neither name is shown as an ID.
  - A document that the developer sends back, or an approved plan that changes, gets a new ID. The old file stays, marked "Replaced by" with the new ID.
  - The report names the plan it checks. `verdict.py` compares that plan with its seal; a mismatch gives "Not ready".
- The scenarios, the exact rules for the unit tests, the affected features and the settled points follow under "How" in the plan, each under its own heading. The other proof follows "How" in the report.

**Show before and after, at the zoom the change needs.** A diff shows every line and hides what matters. The report shows two versions side by side, each with one plain sentence, and never a diff. The form stays the same at any size; only the zoom changes.

| Change | What the report shows |
| --- | --- |
| A screen | Two full screenshots, never cropped: the developer sees where on the screen it is, and that the rest is right. When the point is small, the page draws a mark over it and the file stays as captured |
| Logic, small plan | The code itself, both versions complete |
| Logic, full plan | 1. The flow before and after, when the order of steps changed. 2. One row per behaviour: situation, before, after, proof. 3. Both code versions, closed, only where the code decides something: a `risk_areas` path, a contract, stored data, the order of events. 4. Every changed file, named once |
| Several packages | One flow and one table for the whole change. Only the code and the files are grouped by package |

- **Write only what the developer must know,** in the plan and in the report. Leave out an empty section, a row where nothing changes, and any "not affected" or "as before". Two things stay even so: a feature that can break because it shares the changed code, and what was not checked.
- **Nothing is written twice.** The rows come from the plan's Scenarios table, the files from its packages.
- **Nothing is left out.** `verdict.py` compares the packages with the changed files. A file that no package owns gives "Not ready". When a fix needs a file the plan did not name, the run adds it to its package with the reason, and the report lists it. A `risk_areas` path, a contract or a changed behaviour needs a new approval. A behaviour that no scenario states is marked in its row.
- **Each round shows its execution time:** the total, the part spent in checks, and the sum of all rounds. A round ends when the next one starts or the verdict is computed, so time spent waiting for the developer is not counted. A skill called alone is one round. **This changes today's rule** (fact 12).

The times come from a script, never from the agent. `run` logs a new `round` event at each start, and `runlog.py rounds` matches it with the times already in `evidence.jsonl`; checks that overlap count once. With no run log, the report says "not available".

Both forms were tried on a real project. A merged change of 44 files and 1,448 changed lines became nine rows and five code pairs, and two of the rows were behaviours that none of its new scenarios states. Run in full on throwaway copies, the same change took two rounds and 28 minutes, 24 of them in checks. All its tests passed, and the separate review still found five blocking defects. In the small fix, five rounds took 73 minutes, 53 of them in checks, so faster checks save more than faster writing.

**Done when:**

- `small-change-ledger` passes and the bug-fix case still passes.
- `small-change-ledger` was run with and without a separate implementer, three times each. If the single agent does not pass as often for fewer tokens, the separate implementer stays.
- `ask-ledger` passes.
- The small trial, repeated under the test-selection rule, runs fewer tests in less time than the first run, and still fails when the old bug is put back.
- A self-test shows the gate rejecting a plan with a test that has no reason.
- A self-test shows the gate printing the `.feature` files that the plan does not name.
- A self-test shows the gate rejecting a plan that lacks one of the three parts, or a bug plan with no steps.
- A self-test shows a changed plan under its old ID being rejected, and a report whose plan does not match its seal giving "Not ready".
- On a copy of the sample whose bug is already fixed on the newest base commit, the plan says so and stops.
- On the sample, a plan with one affected feature taken out gets a review finding.
- A self-test shows a changed file that no package owns giving "Not ready". One that the run added with a reason passes; one on a `risk_areas` path does not.
- A self-test gets the right times for two rounds with overlapping checks and a wait between them.
- A run on the sample, stopped after round 1, is finished by a new session from its files alone.
- The smallest loop draws on at most 15,000 words. That budget is an estimate from the cuts above.

## Phase III: The platform seam

This phase moves text and changes no iOS behaviour.

### Rule 13: Keep platform facts in one folder.

`platforms/ios/` receives what core holds today:

| File | Holds | Comes from |
| --- | --- | --- |
| `discover.sh` | Manifests, schemes, Swift settings, counters | `scripts/discover.sh` |
| `standards.md` | Scan patterns, language, concurrency, memory, SwiftUI and UIKit | `code-standards.md` parts B and C (3, 4, 7) |
| `guide.md` | Capture commands, locked files, where code is tested, frequent bug causes | `test-strategy.md`, `verify`, `debug`, the profile template |

`scripts/discover.sh` keeps guides, CI and git facts, then calls the pack whose manifest it finds. A new required profile key, `platform`, names the pack.

### Rule 14: With no pack, say so and go on.

The loop needs only the project's own commands. For an unknown platform, `adopt` asks for them and the report states "no platform pack: reviewed by core standards only". It never suggests a command from another platform. This alone makes the principles usable on any language.

### Rule 15: Let a script guard the seam.

`leak_check.py` fails when a core file names a platform tool (`xcodebuild`, `simctl`, `gradlew`, `cargo`). `evidence.py` needs no change: it summarised simulated Cargo output correctly.

**Done when:** the iOS evals score as before the move, and `discover.sh` on Rust, Android and empty fixtures prints no Apple command.

## Phase IV: New to a project (use case 2)

### Rule 16: Write the map for the person, not for the agent.

A 2026 study found that generated context files did not raise agents' success rate, while context files added about 20% to the cost. So no skill loads the map by default. `plan` reads only the rows its change touches.

Rename `explore-ios-codebase` to `explore`. It writes `.orchard/map.md` from a new `templates/codebase-map.md`:

- **Required topics:** architecture, external dependencies, navigation, networking, error handling, tests.
- **Optional topics:** state, persistence, concurrency, release.
- **Each row:** the pattern; `Rule` or `Observed`; one file to copy; one exception, or "none found in <n> read".

### Rule 17: Check the map like any other claim.

- **Citations and staleness:** `profile_check.py` with the map's own template. It works today with no code change: it reported the unanswered topic (exit 2) and the changed source file (exit 3).
- **Truth:** trace one real action from the screen to its effect, and correct the map where the trace disagrees.

A rule the developer confirms moves to the profile or the review rules. The map then points to it.

**Done when:** `explore-ledger` passes, including the planted mismatch.

## Phase V: From scratch (use case 3)

### Rule 18: Make the first plan a walking skeleton.

With no code there is nothing to check against and nothing to run. So first build the thinnest app that can produce evidence: one screen, one action, one stored value, with build, unit test, UI test, screenshot and lint all working.

- `adopt` on an empty folder asks once: platform, minimum OS version, first action, architecture (two options, one recommended). Answers are recorded as `stated:`.
- Commands that cannot exist yet are marked `planned`. `profile_check.py` accepts that value and lists it.
- While any key is `planned`, `plan` writes only the skeleton. The plan names the manifests and CI files it creates, and leaves them out of the lock.
- The developer makes the first commit; no skill does.

### Rule 19: Leave this mode as soon as it works.

When every `planned` command has run with exit 0, the project is use case 1. There is no separate "new app" workflow to maintain. With no spec, the developer's dated words are the basis (`Team decision`, which exists today).

**Done when:** `start-empty` passes, and a second, small change runs on the result.

## Phase VI: Other platforms (use case 4)

### Rule 20: Ship a pack only with a sample that proves it.

Start with **C/C++**. CMake, CTest and the address sanitizer ran on this machine; Cargo, Gradle and `adb` are not installed. It also tests the seam hardest: no screen, and sanitizer runs, which no skill asks for today. It may also run inside the eval sandbox that blocks SwiftPM (not tested).

Rust and Android follow when someone needs them. Until then, Rule 14 covers them.

**Done when:** `cpp-ledger` passes and no core file changed to make it pass. If one had to, the seam is in the wrong place.

## What happens to each skill

| Today | After |
| --- | --- |
| `adopt` | Kept. Adds the empty-folder start, `platform` and `planned` |
| `explore-ios-codebase` | Renamed `explore`; one file out; works on any platform |
| `plan` | Kept. Small plan for any small change |
| `implement`, `test`, `debug`, `debt` | Kept. iOS parts move to the pack |
| `verify`, `handoff` | Merged into `verify`: collect the evidence, print the verdict, write the report in the form of Rules 11 and 12. Also answers "I changed this, prove it" with no plan |
| `run` | Kept, shortened. Writes small changes itself; can resume |
| `review`, `update-docs`, `retro` | Kept, shortened |

13 skills become 12; 3 workflows become 2; 7 role files become 3.

## What does not change

- Two approvals by the developer, and no commit by any skill.
- The author never reviews. A test is seen failing first, then held by its hash.
- Gherkin `.feature` files stay required; an empty folder is enough to start.
- No new dependency or service. The only new script is the iOS half of `discover.sh`.

## Order and cost

Phase 0 → I → II → III, then IV, V and VI in any order. Each phase lands alone and leaves a working skill set, so you can stop after any of them. A phase that adds, renames or merges a file also updates `AGENTS.md`, `docs/scopes.md`, the plugin links, the README and the skill map, whose generator names the skills in code. The last full smoke run (16 cases, one run each, both arms) took 34 minutes and cost 18.63 USD on your account. Run only the affected cases per phase, and the full suite at the end.

## Risks

| Risk | What catches it |
| --- | --- |
| Moving text drops a rule | The iOS evals before and after; the list of removed lines, read by a separate reviewer |
| "Small" is used to dodge a full plan | A new check in `gate_check.py` rejects a small plan that owns a `risk_areas` path; the reviewer checks the other limits |
| The session that planned a small change also codes it, and misses its own mistake | The separate reviewer, who never sees that session's reasoning; the red run; the computed verdict |
| The agent settles a product decision by itself | The reviewer checks each settled row against its source; the second half of `ask-ledger` |
| "Not ready" too often, on machines with no simulator | The waiver at approval (Rule 5) |
| One eval run is noise | Three runs before a decision (Rule 3) |

## Decisions

Made by the developer on 2026-12-22.

1. **A promised picture that is missing blocks acceptance (Rule 5).** **Yes.** Without it, "evidence" stays optional for UI work.
2. **One `change` workflow instead of two (Rule 8).** **Yes.**
3. **The second platform (Rule 20).** **C/C++.**
4. **Only product decisions are asked (Rule 11).** Everything else the agent settles, with proof.
5. **Every report shows the execution time of each round (Rule 12).** **Yes.**
6. **Logic is shown as before and after, never as a diff (Rule 12).** **Yes** for a small change. The form for a large change is a proposal.
7. **The plan has three parts: What, Why and How. The report leaves out Why (Rule 12).** Decided on 2026-12-23.
8. **Every plan and report has an ID: the day, a letter, a number (Rule 12).** Decided on 2026-12-23.
9. **The base is always the latest base branch, unless the developer names another one beforehand (Rule 11).** Decided on 2026-12-23.
10. **Pictures in a plan and a report are full screenshots, never cropped (Rule 12).** Decided on 2026-12-23.
11. **Scenarios and unit tests are kept apart (Rule 4).** Asked for on 2026-12-23. That a new scenario needs its own scenario test is a proposal.
12. **Every result in a report stands with its evidence (Rule 5).** Asked for on 2026-12-23.
13. **A test runs only when the change can make it fail (Rule 7).** Asked for on 2026-12-23. Each test has a reason; there is no fixed time limit.

## Sources

- [Rules of Machine Learning](https://developers.google.com/machine-learning/guides/rules-of-ml): the format of this plan.
- [Skill authoring best practices](https://platform.claude.com/docs/en/agents-and-tools/agent-skills/best-practices): evals first, references one level deep, scripts for fixed steps (Rules 2, 10, 15).
- [Evaluating AGENTS.md](https://arxiv.org/abs/2602.11988): effect of context files on success and cost (Rule 16). Python repositories only.
- [How Many Instructions Can LLMs Follow at Once?](https://arxiv.org/abs/2507.11538): accuracy falls as instructions are added (Rule 10).
- [Spec-driven development, Technology Radar](https://www.thoughtworks.com/radar/techniques/spec-driven-development): heavy workflows and long specs that are hard to review (Rule 7).
- [Subagents, OpenAI](https://learn.chatgpt.com/docs/agent-configuration/subagents): subagents use more tokens than one agent, and parallel writing can conflict (Rule 7).
- [What Comes After Loops?, OpenAI DevDay 2026](https://zenn.dev/elith/articles/devday-exchange-tokyo-2026): start with one agent, and reread a work log before resuming (Rules 7, 9). Read in one attendee's notes only.
- [After loops, Ena Pragma](https://enapragma.co/field-notes/after-loops-openai-anthropic-agree-on-less-than-the-video-says): the origin of the second principle. An opinion piece; Orchard's own reason is the first principle.
- [SMURF: Beyond the Test Pyramid](https://testing.googleblog.com/2024/10/smurf-beyond-test-pyramid.html): test choice trades speed against fidelity (Rule 4). Read in excerpts only.
- [Walking skeleton, ACCU 2012](https://accu.org/content/conf2012/Walking_skeleton.pdf): the thinnest slice that builds, deploys and tests end to end (Rule 18). Read in excerpts only.
