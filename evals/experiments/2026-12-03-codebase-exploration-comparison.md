# Five public codebase exploration skills on a private iOS app

## Decision

Keep Orchard for the code-owner report. Add the iOS Architect classifier and Quokkify’s search for exceptions. Use Axiom for focused SwiftUI investigations, GitHub for a reusable repository inventory, and Microsoft for onboarding material when a team wants a wiki. The comparison exposed two corrections to our reports on that app: some cited standards are local-only, and some existing features depart from the documented state pattern.

## Trial design

- Compared on 2026-12-03. Target: a private iOS app at one pinned commit. Its name and the links into its source are left out here. The earlier Orchard run on the same revision is the baseline.
- Selection: five public, inspectable procedures chosen for fit with senior iOS ownership, distinct methods, and verifiable outputs. Two specialize in iOS and three in repository onboarding. The order below is a judgment for that role. No usage leaderboard or comprehensive census was available.
- Common questions: Which architecture names fit? Which rules govern a new change? Where does a real effect run? What does a test or CI record actually prove? What can a contributor reproduce from a fresh clone?
- Method: one evaluator already familiar with the app, one local developer checkout and a separate Git checkout of its tracked files at the same SHA. Read each pinned procedure and applied its relevant discovery steps. Ran GitHub’s unmodified scanner in the separate checkout; the other four procedures are Markdown and were applied manually. Inspected Git history, source, tests, manifests, and ignored guidance. No installation, source changes, new app test runs, or deployment.
- Scope: a comparison of selected workflows, not five independent full plugin runs. Axiom was scoped to the notification feature; no whole-app score. For Microsoft, exercised the staff audience’s decision and failure-mode analysis. For GitHub, ran the scan and checked its results against source. Neither the seven-document set nor the four-audience wiki was generated. No timing, token, or defect-detection rankings.

## Results by skill

### 1. Quokkify — codebase-onboarding

- [Pinned procedure](https://github.com/quokkify/skills/blob/6899fbf91b35a42d0adc3d049c4cc8943c62a86f/skills/repository/codebase-onboarding/SKILL.md). Closest general-purpose peer: compare examples before declaring a convention; distinguish exceptions; pair a change location with a verification route.
- Trial: sampled Settings notifications, Settings language, and one details screen. Notifications and language expose intents and reduce events. The details screen exposes individual published properties and directly constructs a reporting view model. The first two are suitable reference implementations for new stateful features. The third is an existing variation; the source does not establish that the team approved an exemption.
- First-change result: if a failed toggle leaves the wrong value visible, inspect the save path of the notification view model and its rollback test. If both account and member requests encode a preference incorrectly, inspect Data mapping and its request fixture. Similar visible symptoms have different edit locations.
- Orchard comparison: both skills trace real actions and distinguish rule from observation. Quokkify gives a clearer procedure for finding a counterexample. Orchard is more explicit about target constraints, what commit a release run covers, and correcting an initial prediction.
- Evidence: notification save, language reducer, details screen.

### 2. iOS Architect — existing-codebase analyser

- [Pinned analyser](https://github.com/kbelasheuski/ios-architecture-skills/blob/a4b9f6f03b44f76296ad3a7fa01d8bb0443d256d/plugin/skills/ios-architect/references/analyser.md). Best specialist here for discriminating between plausible Swift architecture names.
- Trial: checked target dependencies, package resolution, TCA imports, feature state ownership, and navigation. The code supports Clean Architecture at app level, observable view models with MVI-style unidirectional state in sampled Settings features, and Coordinators for navigation. The local standard specifies Intent → Event → State. “TCA-style” can describe the reducer resemblance; no Composable Architecture package or import was found. Tuist defines build targets, but the feature folders compile into the app.
- Orchard comparison: Orchard already separates architecture layers and SDK boundaries. The analyser contributes explicit competing explanations and confidence based on wiring. Its refactor/migration recommendation and numerical health scores would require evidence beyond this onboarding trial.
- Evidence: feature target membership, Home coordinator, package resolutions.

### 3. GitHub Awesome Copilot — acquire-codebase-knowledge

- [Pinned procedure](https://github.com/github/awesome-copilot/blob/248b8a4c2574212218cf6b219c9d8c6eca1eefca/skills/acquire-codebase-knowledge/SKILL.md) and [scanner](https://github.com/github/awesome-copilot/blob/248b8a4c2574212218cf6b219c9d8c6eca1eefca/skills/acquire-codebase-knowledge/scripts/scan.py). Best for a repeatable initial inventory and a persistent set of reference documents.
- Trial: ran `python3 -I scan.py --output <temporary file>` from the clean checkout of the app. Exit 0. It found GitHub Actions and reported 58 history touches for `Project.swift`, 46 for `CompositionRoot+Home.swift`, and 40 for `CompositionRoot.swift` in its 90-day scan. Those are navigation hints, not defect counts.
- The manifest section listed Gemfile, Gemfile.lock, Makefile, package-lock.json, and package.json. It missed `Project.swift` and `.package.resolved`; the entry-point and lint sections found nothing. Manual inspection found `AppMain.swift` and `.swiftlint.yml`. These misses belong to the scanner; the surrounding skill explicitly asks for follow-up investigation.
- Orchard comparison: add bounded history when it changes where an owner should look. Keep Orchard’s Tuist/Xcode discovery and run evidence. Detecting a workflow directory cannot tell an owner which tests ran on a release commit.
- Evidence: manifest, entry point, lint config.

### 4. Axiom — audit SwiftUI architecture

- [Pinned skill](https://github.com/CharlesWiltgen/Axiom/blob/d77408d93570644e5dfe3a14e201f188767bcb26/axiom-codex/skills/axiom-audit-swiftui-architecture/SKILL.md). Best here for verifying feature state ownership and deciding whether a suspicious source match is a real boundary violation.
- Trial: inspected the switch binding, the view’s tasks, the view model, the save path, and unit assertions. The view owns the model’s SwiftUI lifetime and forwards intents. Its `Task` delegates to the model. The model owns the optimistic switch, holds additional writes while one is pending, and restores confirmed state when saving fails. The gated unit test observes the switch before releasing the simulated server response.
- Orchard comparison: Orchard already reached the optimistic-update conclusion. Axiom added a specific review technique: inspect what the view’s task does before flagging it. It supplied no release result in this exercise. The feature-level result is not a whole-app health score.
- Evidence: view handoff, failure handling, test assertions.

### 5. Microsoft Deep Wiki — wiki-onboarding

- [Pinned skill](https://github.com/microsoft/skills/blob/47eb3888eb42aef074fcb617931bf6e5934e45d9/.github/plugins/deep-wiki/skills/wiki-onboarding/SKILL.md). Best for explaining decisions and failure modes to different audiences.
- Staff-guide trial: extracted two documented decisions. UI tests select bundled translations because Crowdin could retain a test’s language for subsequent launches. The production adapter attempts to restore the previous SDK locale after an unsuccessful switch because the SDK records the selection before its download finishes. A second example comes from CI: a release-branch push gives the shared workflow the branch ref it needs; a pull-request event would supply a merge ref.
- Orchard comparison: earlier Orchard reporting already showed which localization service production and tests use. The additional value was capturing *why* and what failure the design avoids. The four audience guides and their length and diagram requirements exceed the requested owner handoff. No rationale was attributed to a dependency without a source.
- Evidence: test localization switch, Crowdin recovery, release branch trigger.

## Corrections and priorities for Orchard

1. **Identify who can reproduce a rule.** In the developer checkout, `git ls-files --error-unmatch` and `git check-ignore -v` showed that `.orchard/review-rules.md`, `.claude/ios-review-rules.md`, `AGENTS.md`, and `Tests/AGENTS.md` are local. They were absent in the tracked checkout. The local review guide is marked confirmed. `Tests/README.md`, `Project.swift`, and `.swiftlint.yml` are tracked. Report authority, distribution, and mechanical enforcement separately.
2. **Try to falsify each headline pattern.** Inspect the documented standard, two unrelated implementations, and one apparent exception before saying how broadly it is adopted. A missing literal `private func reduce` alone proves little: Settings also has a reducer declared with different visibility. Read the wiring. Report “required for new feature view models” separately from “observed in existing features.”
3. **Explain one high-impact decision.** For an SDK or platform boundary, record the production implementation, test substitute, sourced reason, and resulting coverage gap. Crowdin gives a concrete example.
4. **Keep exact-commit release evidence and prediction-before-trace.** Orchard tied the release upload to a successful run while recording that the build job had no Swift test step. It also traced a UI prediction into a failure-path assertion. These are valuable features of the owner report. Release run · testing documentation · Makefile reality.
