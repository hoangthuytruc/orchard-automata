# Local check results

Date: 2026-12-03. Host: macOS, Apple Swift 6.4.2, Xcode 27.2.

## Unit tests

Command: `env CLANG_MODULE_CACHE_PATH=/private/tmp/apple-practice-checks-cache XDG_CACHE_HOME=/private/tmp/apple-practice-checks-cache swift test --disable-sandbox --parallel > test-output.log 2>&1`
Exit status: **0**. Swift Testing: two tests passed, including three parameterized cases. XCTest async test ran in the same package. See [log](test-output.log).

## SwiftUI typecheck

Command: `env CLANG_MODULE_CACHE_PATH=/private/tmp/apple-practice-checks-cache swiftc -typecheck -warnings-as-errors SwiftUIProbe.swift > swiftui-typecheck.log 2>&1`
Exit status: **0**. Log empty. The probe includes modern and legacy modifiers; this establishes compilation on the host SDK, not runtime design quality or minimum-OS compatibility. See [probe](SwiftUIProbe.swift).

## Source hashes

| File | SHA-256 |
| --- | --- |
| `Package.swift` | `1d0b56364e134c3fa63730d7d9c5f5113ea755bc03d3b049cb8dffe83c43cae9` |
| `SwiftUIProbe.swift` | `c5f4ebf921cf9157c7bb0957199c8c00264b189e1efa1e77b3096cb11b775f9b` |
| `Sources/ApplePracticeChecks/ApplePracticeChecks.swift` | `a592accbe0522d2ca5c1fbfc2323e7857fd587e93c6ac5f9ca138ae7ccca20df` |
| `Tests/ApplePracticeChecksTests/ApplePracticeChecksTests.swift` | `deeb598d60c8d691fbba65b56924106ec52375eb91960df1da3dd01a955f2e6b` |
