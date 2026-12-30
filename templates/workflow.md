# Workflow: <name>

<!-- Copy into .orchard/workflows/ of a project and edit. Every heading is required (docs/workflow-model.md). Never name a tool or a model: name a role and a tier. -->

## Trigger

<What starts this workflow?>

## Inputs

- <The task and the profile keys it reads, e.g. `test.unit`, `base_branch`. Platform values are profile keys, never written here>

## Roles

| State | Role | Tier | Skill |
| --- | --- | --- | --- |
| <State> | <Coordinator / Planner / Plan verifier / Implementer / Verifier / Reviewer / Documenter> | <strong / light / set by plan> | <skill> |

- Plan verification: <on | off>. On, the default, starts a separate plan verifier before approval (one more agent per plan).

## States

| State | Entry | Action | Exit | Evidence |
| --- | --- | --- | --- | --- |
| <Name> | <What must be true?> | <What happens?> | <What must be observed?> | <Where it is recorded> |

## Transitions

- `<From> → <To>` when <observable condition>.

## Gates

| When | The developer decides | Shown |
| --- | --- | --- |
| Before | <What is approved before any code> | <The plan: before and after for each scenario> |
| After | <Accepts or sends back> | <The report: expected and actual for each scenario> |

## Ends early when

- <Condition that would force a guess> → report both sides and end.

## Recovery

- <Failure, missing input or interruption> → <state and next action>.

## Handoffs

- <Action that belongs to a person after Ready, its owner, and the evidence supplied>.
