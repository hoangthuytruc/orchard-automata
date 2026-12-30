# Workflow model

A workflow is a directed graph: **states**, and **transitions** guarded by conditions someone can observe. It is the [first principle](principles.md) as a structure: no transition depends on an agent's statement. This file names no tool, no model and no project.

## Required fields

A workflow file has the nine headings of the [template](../templates/workflow.md), each one filled.

## State contract

Each state says: what must already be true (**entry**), who does the work and on which tier (**role**), what is done (**action**), what result must be observed (**exit**), and where that result is recorded (**evidence**).

## States

`Intake → Plan → Implement → Verify → Review → Ready`

```mermaid
flowchart LR
    T([Trigger]) --> Intake
    Intake -->|a basis for every scenario| Plan
    Plan --> P1{{Gate 1: the developer approves the plan}}
    P1 -->|changes asked| Plan
    P1 -->|approved| Implement
    Implement -->|changes in one tree| Verify
    Verify -->|affected checks recorded on the final change, or what could not run named| Review
    Verify -.->|a check fails, round left| Implement
    Review -.->|finding in the code, round left| Implement
    Review -.->|finding in the plan itself| E
    Review -->|no blocking finding and once-per-run checks done, or rounds used up| Ready
    Plan -.->|missing requirement| Intake
    Implement -.->|guessing needed: conflict, lock, wrong plan, missing key| E([Ends early: report with both sides])
    Ready --> P2{{Gate 2: the developer accepts or sends back}}
    P2 -->|accepted| U[update-docs: knowledge base diff]
    U --> H([The developer: commit, pull request, merge, release])

    classDef gate fill:#fde68a,stroke:#b45309,color:#000
    class P1,P2 gate
```

The plan is written in `Intake` and `Plan`, the code in `Implement`, and the report at `Ready`. Yellow nodes are the developer's two gates. Dashed edges are failure paths. A run can end early from any state; the diagram shows it once. `Ready` publishes nothing.

## Gates

The developer decides twice, each time from evidence ([principles](principles.md)):

| Gate | The developer decides | What they are shown |
| --- | --- | --- |
| 1. Before any code | To approve the plan or ask for changes: scope, scenarios, split, base branch | One plan file: before and after for each scenario; every open question, asked once; the plan verifier's objections |
| 2. At the end | To accept the report or send it back | One report: expected and actual for each scenario; what did not run; the remaining findings |

Outside these gates, the developer confirms the project profile once (`adopt`). After acceptance, `update-docs` writes the knowledge base; its diff, the commit, the pull request, the merge and the release are the developer's: the workflow's handoffs.

Between approval and the report, the run asks nothing. It **ends early** when going on would mean guessing: a conflict that no written decision settles ([scenario gate](../references/scenario-gate.md), section 2), a locked file that would have to change, a file the package does not own, a plan that is wrong, or a required profile key that is missing. Review rounds that run out do not end it: the remaining findings go into the report.

The **verdict** is what `scripts/verdict.py` prints at `Ready`: `Ready to accept`, `Not ready` or `Blocked`. It informs the developer; it does not decide acceptance.

## Roles

A role is a function in a workflow, not an agent: one agent may hold several. Agents do not talk to each other; they work through files: the plan, the brief, the diff, the evidence, the report.

| Role | Does | A separate agent? |
| --- | --- | --- |
| Coordinator | Starts each role and checks each transition's evidence. Does none of the work | No: the session the developer started |
| Planner | Writes the plan with the developer | No |
| Plan verifier | Checks the draft plan's claims against the code and the sources, read-only, before approval | Yes, unless the workflow file or the developer turns it off |
| Implementer | Writes tests, then code, for one work package | Yes, one per package |
| Verifier | Runs the project's checks and records results | No: scripts produce the evidence |
| Reviewer | Judges the change against the plan, read-only | Yes, always |
| Documenter | Writes the report, and after acceptance the knowledge base | No |

## Tiers

A state names a tier, never a model: **strong** or **light**. The plan gives each package a tier and a one-line reason: strong when the cause or the design is uncertain, or when a mistake would reach a shared contract, stored data, sign-in, payments or concurrency; light otherwise. A fix takes its tier from its finding the same way. Where the plan says nothing, implementation and fixes run light and the full review runs strong.

A **loop** is one attempt at one package inside a round. A package that fails two loops on its tier runs its third on strong, with both failures in its brief. After that it is not tried again: the report lists it as not delivered, and the run goes on with the other packages.

## Rules of a run

1. **The plan is the contract.** Every agent works from the approved plan file, not from what another agent said. `plan_seal.py` binds the approval to the text.
2. **The brief is the agent's whole world.** It carries everything the agent needs and nothing else.
3. **One writer per file.** The plan gives each file to one package. Packages share one tree or have a working copy each; a conflict between working copies ends the run, because the split was wrong.
4. **Judgement stays independent.** The reviewer never sees the author's reasoning, never edits, never fixes. The agent that fixes a finding is not the one that raised it.
5. **One shared test device, one run.** Two test runs on the same device stall each other.

One round, at most three per run, is described in [run flow](../references/run-flow.md), section 7.

## Run log

Every run appends one record to the run log on the developer's machine. `scripts/runlog.py` writes it; no agent recalls it, and no number in it is estimated. Its fields are the script's (`runlog.py --help`). `retro` reads it.
