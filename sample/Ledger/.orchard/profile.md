# Project profile: Ledger (sample)

Status: confirmed 2026-11-26 by the skill-set owner (sample project)

## 1. Where the truth is

| Key | Value | Source |
| --- | --- | --- |
| knowledge_base | docs/features/*.feature | stated: owner 2026-11-26 |
| knowledge_base_check | `python3 -I "$ORCHARD/scripts/gate_check.py" docs/features/Purchases.feature --id-pattern '@TS_LED_\d{3}'` ($ORCHARD: the skill set root) | stated: owner 2026-11-26 |
| scenario_id_pattern | `@TS_LED_\d{3}` | stated: owner 2026-11-26 |
| register | docs/features/<Feature>.requirements.md | stated: owner 2026-11-26 |
| spec_source | docs/specs/ | stated: owner 2026-11-26 |
| design_source | docs/design/figma-LED-7.md (frames 210:14, 210:31, 210:44) | file:docs/design/figma-LED-7.md#cd0393d9 |
| tracker | docs/tickets/ (read-only) | stated: owner 2026-11-26 |
| source_ranking | current spec (docs/specs/purchases-v3.md) > design notes > ticket acceptance criteria > ticket comment; purchases-legacy.md is superseded; a newer spec release wins over an older page; on labels, layout and visible controls the pinned design wins over the spec | file:docs/specs/purchases-v3.md#70a2f2a5 |

## 2. What counts as proof

| Key | Value | Source |
| --- | --- | --- |
| build | swift build | file:README.md#9640b755 |
| test.unit | swift test --filter <TestClass or TestClass/method> | file:README.md#9640b755 |
| test.behaviour | `xcodebuild test -project App/LedgerApp.xcodeproj -scheme LedgerApp -destination 'platform=iOS Simulator,id=<udid>' -only-testing:LedgerAppUITests/<TestClass or TestClass/method>` (through the UI, on the simulator of `device_policy`); in-process: swift test --filter <TestClass> | file:README.md#9640b755; file:App/LedgerApp.xcodeproj/xcshareddata/xcschemes/LedgerApp.xcscheme#e8a63ab9 |
| test.visual | disabled (no snapshot test; screenshots and recordings of the app are evidence, not a visual test) | stated: sample author 2026-11-26 (owner to confirm) |
| test.integration | none (no test backend) | stated: owner 2026-11-26 |
| lint | none configured | stated: owner 2026-11-26 |
| pr_check | swift build && swift test | stated: owner 2026-11-26 |
| base_branch | main | stated: owner 2026-11-26 |
| generate | none | file:Package.swift#860470af |
| affected_map | none (one module: every unit test is affected) | stated: owner 2026-11-26 |
| device_policy | each run creates its own simulator, drives it by id and deletes it at the end: xcrun simctl create "Ledger-<run>" "iPhone 17 Pro" com.apple.CoreSimulator.SimRuntime.iOS-26-1; never a simulator another run has booted | stated: sample author 2026-11-26 (owner to confirm) |

## 3. What must not be touched

| Key | Value | Source |
| --- | --- | --- |
| backend_environments | none | stated: owner 2026-11-26 |
| locked_globs | `docs/features/*.feature docs/features/*.requirements.md .swiftlint.yml .swiftformat .swift-format .github/workflows/* .gitlab-ci.yml .circleci/* bitrise.yml Jenkinsfile fastlane/Fastfile **/*.xctestplan **/xcshareddata/xcschemes/*.xcscheme codecov.yml .codecov.yml Package.swift Package.resolved **/xcshareddata/swiftpm/Package.resolved Podfile Podfile.lock Cartfile Cartfile.resolved project.yml Project.swift Tuist/Package.swift .orchard/** !.orchard/runs/**` (the core default) | stated: owner 2026-11-26 |
| risk_areas | Sources/Ledger/ (the balance rules every screen reads) | stated: sample author 2026-12-11 (owner to confirm) |
