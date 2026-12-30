---
name: explore-ios-codebase
description: Map how an unfamiliar iOS, macOS, or Swift project is developed, tested, and deployed. Use for code-owner onboarding. Verify the resulting map by tracing one real action through source.
---

# Explore an iOS codebase

Explore read-only. Return a concise onboarding report in the four sections below. Cite the file, symbol, build setting, or CI run behind each material claim. Name the target, scheme, or configuration when the answer varies. Mark gaps as unknown and say where you looked. In Orchard, follow the [evidence principles](../../docs/principles.md).

- Lead with the project's engineering standards: name the app architecture and the feature state pattern before paths, commands, or build results. Prefer short bullets. Give the checkout, local build command, strongest result for that commit, and main verification gap in a compact baseline.
- Under Development, Testing, and Release, label actionable rules **Required for every change** or **Required when …**. Scope “every” explicitly (every code change, every PR, or every release). Give the trigger, action, source, and enforcement if known. Distinguish contributor, agent, and release-owner instructions.
- Label existing implementation choices **Observed** when no rule requires them. If documentation and automation disagree, give both findings. A configured CI job proves a merge gate only when the applicable merge rules require its result.
- For each standard record its authority, availability, and enforcement independently. In Git, check whether its source exists at the inspected commit (`git ls-tree HEAD -- <path>`); use `git check-ignore -v -- <path>` for local guidance and check for working-tree edits. Identify the actual compiler constraint, lint rule and severity, failing check, or review instruction. State what the check catches and whether it ran on this commit. A local guide can be authoritative for its audience even when a fresh clone lacks it.

## 1. Development

- **Name the patterns first.** For app layers, feature state, navigation, dependency injection, and data access, use the project's terminology when available. For each material pattern give its scope, governing rule, and one concrete place the developer follows it. Verify names against review standards, target dependencies, and a representative implementation. When the project implements a familiar pattern itself, describe the resemblance precisely; attribute a named library only with package and API evidence. Mark an inferred pattern as observed.
- **Recommend code to copy.** Before describing a pattern as widespread, inspect two independent implementations where available and actively look for a counterexample. Read callers, wiring, and extensions; symbol counts only locate candidates. Name a reference implementation, the exact aspect to copy, and any verified variation. Call a variation an approved exception only if a source grants that exception. Scope conclusions to the sample.
- **Build from a fresh checkout.** Identify the workspace, project generator, or package used by the team. Record the documented setup and build commands, required Xcode and Swift versions, targets, shared schemes, and configurations. Read deployment targets from effective build settings or package platform declarations. Mark commands as documented, observed in CI, or run locally.
- **Describe implementation decisions.** Use Development for writing code. For a new screen, endpoint, or storage change, identify the owning layer, the interface to use, and where the concrete implementation is wired. Check contributor standards as well as target membership. Include relevant platform constraints, entitlements, and framework choices.
- **Map external dependencies to coding tasks.** Read the manifest, resolution file, and representative call sites. For each major SDK, give its purpose, owning target or adapter, and the interface a feature consumes. Identify which choices are mandated and which are current wiring. For dependencies that affect user-visible behavior, cover the resource or data source, production configuration, and test substitute where relevant.
- Explain one consequential SDK or platform decision using a source that records why. Connect the production behavior, failure mode, test substitute, and resulting coverage gap. If the reason is unknown, say so. Use focused Git history when it settles a conflict or identifies a useful starting point.
- **Map ownership and dependencies.** List core targets and modules, their source folders, responsibilities, and dependency direction. Use target membership, package manifests, and imports to establish boundaries. Identify the entry point, where production dependencies are assembled, and how navigation works. For representative features, locate state ownership, networking, persistence, and concurrency boundaries. Describe meaningful differences between features.

## 2. Testing

For each unit, integration, or UI suite found, record what behavior it exercises, which dependencies are real or replaced, and how to run it locally. Inspect representative assertions, scheme test actions, test plans, and CI invocations. A test target alone does not establish coverage.

Identify suites selected for pull requests and releases, including exclusions and device or environment requirements. Cite a run when reporting execution or results. If only configuration is available, report which tests it selects. Claim that a check blocks merging only when the repository rules or equivalent evidence establish it.

## 3. Release (review through deployment)

- **Submitting changes.** Put ticket scope, PR title and body, review checklists, and merge rules here. State which checks run automatically, which require reviewer sign-off, and which apply only to release owners.

Follow the project's release path from its trigger through build, test, archive, signing, and distribution to the actual destination, such as TestFlight or the App Store. For a package, follow its version and publication path instead. Record the scheme and configuration, version and build-number source, scripts or CI jobs, manual handoffs, and where to inspect a failed release. Cite configuration and release records where available. Identify steps managed outside the repository as unknown when their settings are unavailable. Inspect existing evidence without triggering a release.

## 4. Verify the map with an end-to-end code trace

1. Choose one real action that crosses a meaningful boundary, such as saving an edit. For a library, start at a public API. Before tracing, use the draft map to predict the entry point, state owner, concrete dependency, and observable result.
   State which architecture or feature rule the action exercises. Check where the implementation follows or departs from that rule.
2. Follow the actual calls from the entry point to the effect and back to the caller or UI where applicable. Resolve protocols at the production wiring site. Cite a path and symbol for each hop, including any asynchronous handoff. Mark any hop you cannot resolve.
3. Find the closest test. State exactly what it asserts, where it substitutes a dependency, and whether its suite is selected by CI. Record a gap if no test covers the effect. Report a runtime result only if you have execution evidence.
4. Compare the observed path with the prediction. Correct the earlier sections wherever the trace contradicts them. End the report with the observed call chain, what it confirmed or corrected, and what remains unverified. Limit conclusions to the path and configuration traced.
   Identify where a developer would make one representative change on this path, the smallest relevant test command, and which dependency or effect that test leaves unverified.
