# Project profile: <project>

<!--
Copy to .orchard/profile.md. `adopt` drafts it; the developer confirms it.
The profile holds what an agent cannot learn from the code and would otherwise guess. Project facts only: no generic
rule (that is core), no personal setting (that is .orchard/agents.local.md).
(R) marks a required key; `scripts/profile_check.py check` stops on a missing one. A value with no source is
`missing`, never guessed.
Source: `stated: <who> <date>`, or `file:<path>` for a value read from a file git tracks. `profile_check.py stamp` adds
the file's hash and `check` reports a file that changed since. Never cite a file the workflow itself rewrites (a
feature file, a register).
A command is the first code span of its cell; prose around it is a note.
-->

Status: <draft | confirmed <date> by <who>>

## 1. Where the truth is

| Key | Value | Source |
| --- | --- | --- |
| knowledge_base (R) | <folder or glob of the Gherkin `.feature` files, e.g. docs/features/*.feature. Never `none`: a project with no feature files yet names the folder where they will live> | |
| knowledge_base_check (R) | <command that checks the feature files, e.g. `python3 -I "$ORCHARD/scripts/gate_check.py" <file> --id-pattern '<scenario_id_pattern>'`> | |
| scenario_id_pattern | <regex of a scenario id tag, e.g. `@TS_[A-Z]+_\d{3}`> | |
| register | <requirements register path pattern, or none> | |
| tag_policy_untested | <only when the project adds its own tags for a scenario without a test; absent: the core default> | |
| spec_source (R) | <where specs live and how a version is recorded, or `none`> | |
| design_source (R) | <tool and how the reference version is pinned, or `none`> | |
| tracker (R) | <where tickets live, read-only, or `none`> | |
| source_ranking | <only when the team has one, written by hand: which source wins when two disagree, e.g. current spec > design (reference version) > ticket. Absent: two sources that disagree go to a person> | |

## 2. What counts as proof

Only these commands are run. A kind of check with no command is reported as "not run: no command in the profile".

| Key | Value | Source |
| --- | --- | --- |
| build (R) | <command> | |
| test.unit (R) | <command; how to scope it to suites or files> | |
| test.behaviour | <command, in-process; or through the UI with its scope option> | |
| test.visual | <command, or `disabled`> | |
| test.integration | <command and the environments it may target, or `none`> | |
| lint (R) | <command, or `none configured`> | |
| pr_check (R) | <the project's own pre-pull-request checks> | |
| base_branch (R) | <branch work is cut from; the change is the diff from it> | |
| generate | <project generation command needed before a new file is seen, or none> | |
| affected_map | <how to map changed files to tests: a script, a module rule, or `none` (then every check runs again on the final change)> | |
| device_policy | <how to get a simulator of one's own when another run holds one> | |

## 3. What must not be touched

| Key | Value | Source |
| --- | --- | --- |
| backend_environments (R) | <test environments the app may call, or `none`. Never production> | |
| locked_globs (R) | <globs locked from approval to acceptance, separated by spaces, in one code span; `adopt` drafts the default below> | |
| risk_areas | <paths where a mistake is costly: sign-in, payments, stored data, a shared component. A package that touches one runs on the strong tier> | |

## 4. Where the task files and the guides are

All optional.

| Key | Value | Source |
| --- | --- | --- |
| plans_dir | <folder for plan files, out of git. Absent: `.orchard/runs/plans`> | |
| reports_dir | <folder for evidence and test reports, out of git. Absent: `.orchard/runs/reports`> | |
| guides | <guides that `scripts/discover.sh` does not list: each path> | |

<!--
Default `locked_globs`, the one place it is written. The project may add or remove globs. A glob whose folder exists
but matches no file is kept: a file that appears there later breaks the lock. A glob starting with `!` removes what it
matches.
- The knowledge base and its register: `<knowledge_base>`, `<register>`.
- Lint configuration: `.swiftlint.yml`, `.swiftformat`, `.swift-format`.
- CI workflow files: `.github/workflows/*`, `.gitlab-ci.yml`, `.circleci/*`, `bitrise.yml`, `Jenkinsfile`, `fastlane/Fastfile`.
- Test plans and coverage settings: `**/*.xctestplan`, `**/xcshareddata/xcschemes/*.xcscheme`, `codecov.yml`, `.codecov.yml`.
- Dependency manifests: `Package.swift`, `Package.resolved`, `**/xcshareddata/swiftpm/Package.resolved`, `Podfile`,
  `Podfile.lock`, `Cartfile`, `Cartfile.resolved`, and the project's dependency files (`project.yml`, `Project.swift`,
  `Tuist/Package.swift`).
- The skill set's own project files: `.orchard/**`, `!.orchard/runs/**`.
-->
