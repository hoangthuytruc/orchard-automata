# iOS code standards and review

The bar every skill holds code to, and how a change is judged against it. Used by `implement`, `test` and `debt`
(the rules of part C), and by the reviewer role, the `review` skill and the review rounds of a run (all of it). How
a change is proved is in `$ORCHARD/references/test-strategy.md`.

The project's guides and its review rules (`.orchard/review-rules.md`) win over anything here
(`$ORCHARD/references/scenario-gate.md`, section 2); say so in the report when you deviate from this file because of
them. This file is the only home of the finding labels (part D) and the review output (part E).

Contents: A General review · B Mechanical scan · C Topics (sections 1–12) · D Labels · E Output

Some rules here are adapted from an MIT-licensed review skill; see `$ORCHARD/THIRD_PARTY_NOTICES.md`.

## How a review uses the parts

In a review each line is a question with the cheapest way to answer it. A mechanical hit is a candidate; a finding
needs the breaking input, state or ordering, or the missing evidence, plus a concrete fix.

1. **Context first.** Read the plan when there is one, the change's description and linked ticket, the size of the
   diff, the evidence that exists for it (CI checks, a verify evidence file), and the project's guides and review
   rules. Know what the change is for before reading a line.
2. **General review** (part A) on the change as a whole, before any line.
3. **Mechanical scan** (part B) for candidates.
4. **Line review** (part C, "Look for") of every changed file in full, plus the types it depends on.
5. **Counterexamples.** List the assumptions that make the change look right and try to break each with a concrete
   input, state or ordering: nil, empty, duplicate, stale async result, cancellation, second tap, month boundary,
   time zone, concurrent writer. Keep only what holds up against the intended contract.
6. **Sort and write** with the labels (part D) in the output format (part E).

Not reviewed by hand: formatting, import order and anything the linter enforces. A lint breach is a finding only
when something works around the linter (an inline disable without a reason).

## A. General review (the whole change)

These are judged on the change as a whole. What they turn up is written as open questions to the author, in
plain words, never forced onto one line.

**Fit**
- Does the solution fit the problem, at the size of the problem? Signs of over-engineering: a simple `if` replaced
  by a strategy, a factory and a registry; a protocol with one conformer; a generic with one use; a layer added
  for "later"; a pattern that made the code much longer and no easier to test. A pattern earns its place when it
  solves an extension problem the code actually has.
- The opposite failure: the same technique used for every problem because it is familiar.
- Does everything in the diff serve the stated task? Is it small enough to review well (past roughly 400 changed
  lines, name the split)?

**How it is built**
- Which pattern does the change use for state, navigation, dependency injection and networking, and is it the one
  its neighbours use? A deviation is a decision: it cites a reason or it is a question.
- Is a pattern applied where it pays (a strategy for a growing `switch`, a builder for parameter sprawl), and not
  applied where a plain function would do?
- Responsibilities: one reason to change per type. Can the type be described in one sentence? If requirement X
  changes, which of its methods change, and if Y changes? Signs of trouble: a type that knows the network, the
  storage and the screen; a view model past a few hundred lines; a helper named `Manager` or `Utils`.
- Size signals for triage, never findings on their own: a file past about 300 lines, a function past about 50, a
  type past about 200, more than three parameters, nesting deeper than three levels.

**How it fits the codebase**
- Dependency direction, composition and state ownership as part C, section 6 says. A call to an external
  service goes through a protocol that a test can replace.
- Layer leaks: a persistence, transport or server format type returned across a boundary; a view formatting a
  server value; a use case knowing a screen; a screen calling a repository or the network directly.
- No global mutable state shared between modules.
- Coupling and cohesion: does a change here force a change in an unrelated module? Do the things in one type
  change together and work on the same data? Watch for a whole model passed where one field is used, a boolean
  flag that switches what a function does, and code that reaches into another type's internals.
- Extension without edit: will the next variant need a new case in five places? Will this `switch` grow with every
  new type?
- Substitution: does every conformer honour the protocol's contract (no `fatalError("not supported")`, no error
  the protocol does not promise)?
- Interface size: does a protocol make its users depend on methods they do not call? Is the protocol owned by the
  side that uses it?
- Growth: does the change hold up when the data grows (paging, a list of thousands, a cache with no bound)?

**Open questions**
- Everything above that is not a defect on a line becomes a question to the author: a choice of structure that
  differs from its neighbours, a responsibility in a surprising place, a boundary that leaks, something built
  for later.
- Also what the reviewer could not decide from the change: an unstated requirement, a behaviour that could be
  intended or a bug, a trade-off that needs the author's reason, a product rule with no source.
- One clear question each, in plain words: what you saw (with its `path:line`), what you would expect, and what
  the answer changes. No pattern names and no jargon ("SOLID", "coupling", "design pattern", "architecture"): say
  what the code does and what it costs. Ask about the code, never the person.
- A question is not a way to soften a defect. What is wrong on a line is an inline finding.

**Against the plan** (when there is one)
- Is the design change of the plan what was built? Does every scenario row have its test, and does the test prove
  it? Did anything outside the plan's packages change? Was any test weakened?

**Callers** (with or without a plan)
- When the diff changes what a function, a type, a protocol, a stored or wire format or a shared component does,
  open the callers the diff does not touch (`git grep`, the whole repository). Does each still get the behaviour it
  relies on? A caller that loses one is a finding on the changed line, with the caller's `path:line` as evidence.
- With a plan: is every such caller in the plan's impact section? One the plan did not name is a plan gap, said so.

**Against the sources** (with or without a plan)

A test bound to a scenario proves the scenario, not that the scenario is right. The reviewer reads the product
sources itself; how to read each one and what standing it has is `$ORCHARD/references/scenario-gate.md`, section 1.
Where they are comes from the profile (`knowledge_base`, `spec_source`, `design_source`, `tracker`,
`source_ranking`) and from the ticket the change links.
- Which scenarios does the change touch? With a plan, its scenario rows; without one, the scenarios bound to the
  changed tests and those whose steps describe the changed behaviour.
- For each: open the cited basis at its current version and quote the clause or the frame. Do the scenario's Given,
  When, Then and Examples say what the source says? Does the test's assertion say the same (same value, label,
  error surface)? A scenario with no basis, or with only code or a superseded page behind it, is a finding.
- Did a cited source change since the plan was approved, or since the version the feature file cites?
- The other way: does the diff add a behaviour, a rule, a label, an error or a visible state that no scenario and
  no source states? Does the ticket or the spec for this change require something the diff does not do?
- Labels, layout and visible controls: where the evidence holds a screenshot and the design has the frame, compare
  them.
- A mismatch is an inline finding on the line that shows it (the assertion, or the code that implements the
  behaviour), with both readings quoted and their sources. When a decision rule of the scenario gate (section 2)
  settles it, say in words which reading wins and why; when none does, it is an open question for the owner. The
  reviewer never picks a side no rule gives it, and never edits a scenario.
- A source the reviewer could not open (no access, key missing from the profile) is named under "Sources" in the
  output as not checked, with the reason. It is never passed as checked.

**Verification**
- What evidence exists for this exact change (CI checks, the verify evidence file, test kinds touching the changed
  contracts), and what is missing. The reviewer does not run the tests.

## B. Mechanical scan

Grep the diff for each pattern. Each hit is a candidate to confirm in the line review, never a finding by itself.
Add the project smells listed in its review rules.

- `!` after an identifier or `)`, `try!`, `as!`, `.first!`, `[0]`, `var x: T!` outside outlets
- `DispatchQueue`, `DispatchSemaphore`, `static var`, `@unchecked Sendable`, `nonisolated(unsafe)`,
  `Task.detached`, `Task {`, `MainActor.assumeIsolated`
- `Date()`, `UUID()`, `.random`, `Locale.current`, `TimeZone.current` inside the type under test
- `sleep(`, `Task.sleep`, `asyncAfter`, raised timeouts, `.serialized`
- `@ObservedObject var … = …(` (a model created under the wrong wrapper)
- `onAppear` with a `Task` or an `await` inside; `onChange` beside `onAppear`
- `@Published`
- `try?`, an empty `catch {}`, `catch { throw error }`, `_ =` on a throwing or `@discardableResult` call
- `UserDefaults` near `token|secret|password|key`; string-built URLs (`"https://` with `\(`)
- `accessibilityIdentifier("` with a literal
- `print(`, `NSLog(`, `Logger` interpolation without a privacy level
- `TODO|FIXME|HACK`
- `default:` in a `switch` over an app enum
- `XCTSkip`, `.disabled`, `withKnownIssue` without a reference

## C. Topics

Each topic gives the rules, then what to look for in a change. A rule is not repeated as a question.

### 1. Correctness

**Look for**
- Every new branch has an input that reaches it and a test that proves it. Boundaries: empty, nil, zero, max, one
  element, duplicates, unsorted input, off by one at either end, month or day boundaries, time zones.
- Optionals: what happens when each new `?` is nil? A default from `??` must be a value the product wants, not a
  way to hide a missing one. An implicitly unwrapped property is a hidden force unwrap on every access: inject the
  dependency as a non-optional instead.
- Boolean logic: negated compound conditions (`!(a && b)` is `!a || !b`), inverted guards.
- Sign, unit and rounding: cents versus decimals, percentages, `Int` overflow and underflow, `Double` equality.
- Ordering: does the code depend on dictionary or set order, or on the order async results arrive?
- Check-then-act: a check and the action it guards are separate steps something else can interleave (file
  exists then read, balance read then write, any `await` between the two). Do the action and handle the failure.

### 2. Error handling

**Rules**
- Errors are typed enums, mapped at a clear boundary; no `NSError` domain leaks into a feature. Typed throws only
  for a closed set of errors; plain `throws` for an interface whose errors may grow; `Result` only where an outcome
  is stored or passed later.
- `fatalError` and `precondition` only for programmer-error invariants, never for data or network states.

**Look for**
- Every thrown error reaches the user or a log as a handled case. No `try?` or empty `catch` on a path that
  matters; no catch-and-rethrow that adds nothing. Catch only to add context or to recover.
- An error is handled once: not logged, wrapped and rethrown at every layer. The layer that decides handles it.
- Error types say what went wrong in the domain's terms and carry the context a reader needs (the operation and
  the key values, never a secret). A transport or storage error does not reach a view as is; when wrapped, the
  underlying error is kept.
- Errors are not used for ordinary control flow. Results that matter are not discarded.
- Preconditions are checked before the work starts, so a failure cannot leave it half done.
- A failure leaves state consistent: no half-written store, no spinner left on, no flag set before the work
  succeeded.
- What the person sees on failure names the problem in their words and exposes no internals (no stack, no server
  body, no query).

### 3. Language and concurrency

**Rules**
- Target Swift 6 language mode with strict concurrency. In a project still on Swift 5 mode, write new code that
  would compile under Swift 6: every type crossing an isolation boundary is `Sendable`, UI state is `@MainActor`,
  shared mutable state lives in an `actor` or behind `@MainActor`.
- Structured concurrency first: `async let`, `TaskGroup`, cancellation checked in loops and before expensive work.
  No new `DispatchQueue`, `DispatchGroup`, semaphore, or completion-handler API when an async form exists. Wrap a
  legacy callback once with `withCheckedThrowingContinuation` and resume exactly once.
- `@unchecked Sendable`, `nonisolated(unsafe)`, `Task.detached` and `MainActor.assumeIsolated` are exceptions that
  need a stated reason at the use site (follow the project's comment policy for how). `@unchecked Sendable` also
  needs a lock or queue that guards every access to its mutable state.
- No `!` force unwrap, `try!`, `as!` or implicitly unwrapped optional in production code.

**Look for**
- Mutable state shared across tasks or queues without an actor or `@MainActor`: `DispatchQueue`, `static var`,
  `var` on a non-actor class used from async code.
- Tasks have an owner: a `Task {}` is stored and cancelled with it, or it is a `.task` tied to a view. No
  fire-and-forget work that outlives its screen.
- Independent awaits that run one after another where `async let` would run them together.
- A task group over a large input limits how many children run at once. A fast producer feeding an `AsyncStream`
  has a buffering policy.
- No blocking call inside async code: a semaphore wait, synchronous file or network I/O, a lock held across an
  `await`.
- Cancellation reaches every child and is checked before writes. Long work can be cancelled or times out.
- Stale results: a slower earlier request overwriting a newer one (guard with task identity or cancellation).
- Reentrancy: an actor method awaiting mid-way while state changes underneath.
- Locks: taken in one consistent order, never nested without reason, held as briefly as possible.

### 4. Memory and lifecycle

**Rules**
- No retain cycles: closures stored by a longer-lived object capture `[weak self]`; tasks are cancelled with their
  owner; observations, timers and subscriptions are removed.

**Look for**
- `unowned` only where the lifetime is proven: a callback that can fire after the owner is gone crashes with
  `unowned`.
- Delegates are `weak`, and their protocols are bound to `AnyObject`.
- Notification tokens and `AnyCancellable`s are stored; file handles and streams are closed (`defer`).
- Large data (images, decoded payloads) is not held on the main actor longer than needed.

### 5. Types and API design

**Rules**
- Prefer value types; `final class` when identity or reference semantics are required.
- Access control is the narrowest that compiles; `public` only across module boundaries and documented;
  `private(set)` to expose state read-only.
- Swift API Design Guidelines: clarity at the point of use, argument labels that read as a phrase, `-ed`/`-ing`
  for nonmutating pairs (`sorted()` returns, `sort()` mutates), no needless words, booleans read as assertions
  (`isEmpty`, `hasChanges`), protocols named by capability.
- Public surface is documented with `///` where the project documents APIs; otherwise names carry the meaning.

**Look for**
- A reference type inside a struct breaks value semantics without saying so.
- `some` over `any` where one concrete type flows through; a generic constraint over an existential in a hot path;
  `any` only for truly mixed values.
- No abbreviations the codebase does not use.
- Comments follow the project's policy; no narrative comments, no commented-out code, no TODO without an owner or
  ticket where the project requires one.

### 6. Architecture

**Rules**
- Dependency rule: UI depends on domain, infrastructure depends on domain, domain depends on nothing (no UIKit,
  SwiftUI, URLSession, persistence framework). Every crossing goes through a protocol owned by the consumer side.
  No dependency cycle between modules.
- One owner per piece of state; derived state is computed, never duplicated. Side effects (network, persistence,
  clock, randomness, identifiers, OS services) are injected and happen at the boundary, never inside a reducer or
  a view body.
- Choose the smallest pattern that makes state ownership, dependencies, side effects and tests explicit; escalate
  (MVVM, MVI or reducer, TCA, Clean) only for observed pressure. Consistency with the codebase beats textbook
  purity: match the existing pattern unless the approved plan changes it, with its reason.
- Composition happens in one place (composition root, app assembly). No service locator or singleton for mutable
  state; `static let shared` is allowed only for stateless, `Sendable` utilities.
- Navigation has one owner per flow (coordinator, router, `NavigationPath` owner); views request navigation, they do
  not build destinations from other features.
- Feature code is grouped by feature, shared code by responsibility; a shared folder gaining a feature-specific type
  is a smell. Configuration and environment values live in one place, never hard-coded across features.

**Look for:** the questions of part A, "How it is built" and "How it fits the codebase".

### 7. SwiftUI and UIKit

**Rules**
- A view is a function of state. Views hold layout and presentation only; formatting and business rules live in
  display models or domain types. Prefer `@Observable` over `ObservableObject` where the deployment target allows.
- Every interactive control has a stable accessibility identifier (constants, not literals) and a meaningful
  accessibility label; Dynamic Type works at the largest accessibility sizes; colour is never the only signal.
- Previews exist for every state of a screen or component (loading, empty, error, populated, long text, right to
  left where relevant).
- No work in `body` beyond cheap derivation; expensive computation is memoised in the model.
- Mind type-checker and runtime pitfalls the project documents (for example computed `some View` properties).
- UIKit bridging through `UIViewRepresentable` with a coordinator; no reaching into the hosting controller.
- A picture in the design is one image in the app: export the frame the person sees, at its own bounds, and show
  it. Never ship a larger source to crop, offset or patch in code. Code draws only what changes at run time (text,
  state, data, theme). Hand-tuned offsets or patches around an image mean the wrong thing was exported.
- Whether a screen matches its design is shown by evidence, not by a visual test
  (`$ORCHARD/references/test-strategy.md`, section 6).
- Every question to the owner about how a screen looks or what it says carries the pinned design frame and the app
  render of that state, both as pictures, plus the case in one line (OS, state, action).
- Before editing a shared UI component, list every other screen that uses it and say what the change does there.
  Then decide: change it directly when every caller is in scope, or extend it with an option whose default keeps
  the other screens unchanged.

**Look for**
- Async work starts in `.task`, never in `.onAppear { Task { await … } }`: SwiftUI cancels a `.task` when the view
  disappears; a loose `Task` keeps running and leaks.
- Work that reruns when a value changes (a search text, a selected id) uses `.task(id:)`, not `.onAppear` plus
  `.onChange` wired by hand.
- `.onAppear` holds only light synchronous work: an analytics event, a simple animation, focusing a field.
- `@State` for a value the view owns; `@StateObject` for a model the view creates; `@ObservedObject` for a model
  owned elsewhere and passed in (or an `@Observable` type taken directly when the project targets iOS 17 or later);
  `@Binding` for a parent's value the child edits.
- `@ObservedObject var vm = MyViewModel()` is always a finding: the model is rebuilt when the view redraws, and its
  state is lost.
- `@State` lives in the smallest view that needs it. State that serves one small component, kept high in a large
  parent, redraws the whole parent: move it into its own subview.
- `@Published` only on properties that drive the UI. Raw data and internal bookkeeping stay plain properties.
- A subview receives only the values it shows, not a whole model or a large struct: otherwise it redraws when an
  unrelated field changes.
- View identity is stable: `ForEach` over a stable id, no `id:` on an index or a value that changes; no `if` that
  rebuilds a subtree where a modifier would do. `.id(…)` only to reset a view's state on purpose.
- No API call or server format in a view.
- A view struct past about 200 lines is split into smaller dedicated `struct` views.
- Dynamic Type and VoiceOver are not broken: fixed frames on text, images without labels.

### 8. Performance and reliability

**Rules**
- Nothing blocking on the main thread: I/O, decoding, image work and heavy computation run off `@MainActor`.
- Launch, hang and memory regressions are measured, not guessed (Instruments, MetricKit, XCTest metrics) before and
  after a change that touches them, or the change says "not measured".
- Background work uses the system schedulers (`BGTaskScheduler`, background `URLSession`) with expiration handled.
- Lists that can grow are paged and shown in lazy containers.

**Look for**
- No membership test or lookup in a loop over an array where a `Set` or `Dictionary` fits; no nested loop over two
  growing collections; no sort or filter repeated per row.
- No whole collection or file read to use one element; filtering is pushed down to the store or the request
  where it can be; `lazy` for a chain over a large sequence that is cut short.
- `compactMap` over `map` then unwrap; `reduce(into:)` when building a collection; `Dictionary(grouping:)` for
  grouping.
- No request per item in a loop; list requests fetch only the fields they show.
- A cache has a bound and an invalidation rule.

### 9. Code quality

**Look for**
- Reuse: does a helper, extension or component for this already exist? Search the whole repository, adjacent files
  and shared modules, not the diff.
- Near-duplicates: two blocks that differ by a field name, a string or a constant. One shared function with a
  parameter, not two copies.
- Parameter sprawl: a function gaining one argument per requirement, or more than three; boolean flags that switch
  behaviour, or two flags that exclude each other. Group them in a type or replace the flag with an enum.
- Stringly-typed code: a raw string or number where the codebase has an enum or a constant; event names, status
  values or keys scattered across files; string comparisons that silently depend on case.
- Nesting: an `if` past two levels or a chained ternary; use `guard`, early exits, a `switch` or a lookup table.
- Redundant state: a stored property that could be derived; an observer that a direct call would replace.
- No-op work: a timer, observer or poll that writes or publishes when nothing changed; set a value only when it
  differs.
- Dead weight: unused code kept "for later", a flag nobody reads.

### 10. Security and privacy

**Rules**
- Secrets, tokens and credentials live in the Keychain (or the project's secure store), never in `UserDefaults`,
  plists, source or logs. No secrets in the repository; sample values only in example files.
- App Transport Security stays on; certificate handling is explicit. Inputs from the network, deep links, the
  pasteboard, files or a web view bridge are validated before use.
- Cryptography uses the platform (CryptoKit, Security framework); no hand-written algorithm. Tokens and nonces come
  from a secure random source, never from a seeded or test generator.
- Stored personal data uses file protection that matches its sensitivity, and is removed when the person signs out
  or deletes it.
- `PrivacyInfo.xcprivacy` declares required-reason APIs and collected data truthfully; logs redact personal data
  (`privacy: .private`); tests and fixtures contain no real personal data.

**Look for**
- A Keychain item has an accessibility class that fits.
- URLs are built with `URLComponents`, not string concatenation. Paths from outside are not joined into file paths
  unchecked.
- A check in the app (a role, an owner, a hidden button) is a convenience; the server must also enforce it. The app
  never relies on an id being hard to guess.
- Log lines built from outside input cannot fake another line; analytics events contain no personal data.
- A new dependency comes from a trusted source, is pinned in the resolved file, and has no known vulnerability.

### 11. Tests

**Rules.** The testing rules have one home, `$ORCHARD/references/test-strategy.md`. Two hold for every line of code:
- Every behaviour change ships its tests in the same change, written first and seen to fail for the right reason.
- Never weaken a check to get green: no lowered threshold, loosened assertion, skipped, disabled or deleted test,
  lint rule suppressed in the code, or file taken out of a check's reach. An expectation changes only when its
  source changed, and the change says which (test strategy, section 17).

**Look for**
- Each changed contract has a test at the cheapest kind that can observe it: initial state, trigger, transition,
  side effect, outcome. A test named after the feature is not a test of the branch.
- Does each expected value come from a source that outranks the code, and does no test assert a tuned value
  (test strategy, section 16)?
- Is the set finished and no more: each case catches a failure the others miss; the existing test was extended
  before a new one was added; every changed or removed expectation names its reason; no expectation is left for a
  behaviour the change removed (section 17)? A finding on a test carries the evidence that section lists.
- Are the tests deterministic, with honest test doubles, and written as sections 11 to 13 say?
- Negative and boundary cases exist for the new branches; an error-path test asserts the specific error; a bug fix
  carries a regression test that fails without the fix.

### 12. Delivery hygiene

**Rules**
- Lint is clean with the project's configuration (profile key `lint`); no rule disabled inline without a stated
  reason.
- The smallest change: every changed line traces to a work package or a scenario of the approved plan or, for a
  skill called alone, to the task as the developer stated it. Unrelated cleanups are reported, not done.
- A draft pull-request body follows the project's template. Never attribute code to an
  AI or a tool in any text a skill produces.

**Look for**
- No generated files, secrets, personal data, or report or build artefacts in the change.

## D. Labels

Every inline finding carries a type and a severity. A Blocker or a Risk is High or Medium; a NOTE is Low, NIT, or has none.

| Type | Meaning | Blocks |
| --- | --- | --- |
| Blocker | The change cannot ship: it is broken, or it breaks something else. | Yes |
| Risk | It works, but a likely input, state or ordering would make it fail. | Yes |
| NOTE | Worth knowing; no change required. | No |

| Severity | Meaning | Blocks |
| --- | --- | --- |
| High | A required or planned behaviour is missing or wrong. | Yes |
| Medium | Correct, but a contract has no test, or a standard is broken. | Yes |
| Low | A small defect with little effect on the person using the app. | No |
| NIT | Style or naming. | No |

**What blocks:** a Blocker or a Risk, whatever its severity, and anything at High or Medium. General comments carry no label; when one of them must block, it is also written as an
inline finding on the line that shows it.

A security hole a person could exploit is a Blocker; one that needs unusual conditions is a Risk.

## E. Output

A review has two kinds of comment, and they are never mixed.

**General comments** go in the review's summary: the verdict in one sentence, then the open questions (which
carry everything about how the change is built and how it fits the codebase), verification, and what is good.
They are about the change as a whole.

**Inline comments** are the findings. Each is anchored to one line (or a short range) that the change added or
touched, on the side of the diff where it shows, and carries its type, severity, evidence and fix. Anchor to the
line that causes the problem, not the first line of the function. One problem per comment. A finding about code the
diff does not touch goes to the summary under "Outside the diff", with its `path:line`.

```
## Review: <target>

**Verdict:** <request changes | comment>: <one sentence>. <n> blocking, <n> not blocking.

### Open questions
1. `path:line` <what you saw, in plain words>. <the question>? <what the answer changes>

### Verification
- Evidence: <what ran for this change>
- Gaps: <untested contracts, checks not run, manual sign-off needed>
- Sources: <each source read, with its version or date; "not checked: <source>, <reason>">

### What's good
- <two to four lines the next contributor must not "fix">

### Outside the diff
- `path:line`: <finding about untouched code that the change relies on>

## Inline comments
(most severe first)

### `path/File.swift:42` · Risk · High
**<Short claim.>** <The problem in technical terms; the breaking input, state or ordering, or the missing
evidence.>

Suggested fix: <the concrete change in one or two lines>
```

An inline comment's fix is a suggestion block (` ```suggestion `) only when it replaces exactly the anchored
lines and compiles as written; otherwise it is prose.

Style: exact identifiers; repository-relative paths with line numbers; specific and actionable; no hedging, no
filler, no praise inside a finding, no mention of tools or AI. A section with nothing to say reads "none". The
review never approves.

**Review of fixes.** After a fix round the reviewer gets only the findings that were fixed and the diff since the
last review. It answers per finding: fixed, not fixed, or fixed and broke something (a new finding in the format
above). Then it accounts for every hunk of that diff in a short table: hunk (`path:line range`), the finding it
fixes, or "fixes no finding" with what it changes. A hunk is tied to a finding only when all of it is needed for
that fix. A hunk that fixes no finding is reviewed as new work with the line review, and a hunk in a test file that
changes a test no finding names is always reported: a fix round is where a test is most easily loosened.

**Payload for posting.** For a pull request target the reviewer also writes the same review as JSON, ready for
`POST /repos/{owner}/{repo}/pulls/{n}/reviews`, and names the file on the last line of its message. Posting it is
the developer's decision (`$ORCHARD/scripts/post_review.py`).

```json
{
  "commit_id": "<head sha reviewed>",
  "body": "<the general comments, from Verdict to Outside the diff, as Markdown>",
  "comments": [
    {"path": "Sources/App/File.swift", "line": 42, "side": "RIGHT",
     "body": "**Risk · High. <Short claim.>** <problem>\n\nSuggested fix: <change>"}
  ]
}
```

`line` is a line number in the file at the reviewed head and must lie inside a diff hunk of that file (`side`
`LEFT` and the old line number for a deleted line; `start_line` with `line` for a range in one hunk). A finding
that cannot be anchored this way moves to "Outside the diff". The payload carries no `event`: it is never an
approval.
