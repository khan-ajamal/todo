# Ticked: tooling and guardrails design

Date: 12 Dec 2026. Status: approved by the owner on 12 Dec 2026. The decisions
here are frozen like `docs/REQUIREMENTS.md`: changes go through an explicit
change request from the owner.

## 1. Intent

No line of Ticked will be written by a human. Every line comes from AI agents.
The owner does not read Swift; they judge results (screenshots, test reports,
the app running). So the tooling, not a person reading code, must make sure
that every piece of code:

- is code we actually need (YAGNI),
- is simple (KISS), not repeated (DRY), and well structured (SOLID),
- was written test first (TDD),
- was checked by an independent reviewer agent against its goal,
- was tested on the iOS simulator,
- is secure,
- is based on current, looked-up facts, not an agent's memory.

This document decides the tools, the gates, and how they are enforced, before
any app code exists.

## 2. Goals, non-goals, anti-goals

Goals:

- One command runs every check. The same command runs on the agent's Mac
  (through hooks) and on GitHub (on every pull request).
- Nothing reaches `main` unless every gate passed on GitHub and an independent
  reviewer approved the exact code being merged.
- Tool choices and versions are pinned and written down.
- A small "walking skeleton" (an empty app with every target, one tiny logic
  module and one screen) proves that each gate works: each gate is seen
  failing once on purpose, then passing (RED-GREEN for the tooling itself).

Non-goals:

- No app features. The first feature is built after this, through these gates.
- No App Store delivery pipeline (signing, TestFlight, screenshots for the
  store). That comes later with its own design.
- No paid services.

Anti-goals (a failure even if everything "works"):

- Gates so slow or flaky that agents learn to work around them.
- Tooling code that is bigger or cleverer than the app needs (the guardrails
  must follow YAGNI and KISS too).
- A gate that passes while checking nothing (for example a coverage gate that
  counts generated code, or a snapshot test that re-records on failure).

## 3. Constraints

- No extra cost beyond the owner's Claude subscription and the free GitHub
  plan. No Anthropic API key, no paid runners, no paid tools.
- The repo `khan-ajamal/todo` stays public for good (owner, 12 Dec 2026).
  Free macOS runners, Periphery's free tier and GitHub's free security
  features all depend on this.
- App stack is fixed by the requirements: SwiftUI, SwiftData with CloudKit,
  WidgetKit, App Intents, a share extension, an App Group shared store
  (E1, E2), Firebase Analytics and Crashlytics (V1). Minimum iOS 27 (P3).
- Toolchain: Xcode 27.2 (27B52), Swift 6.4. GitHub's free `xcode-27` runner
  image has Xcode 27.2 and the iOS 27.2 simulator, but its default Xcode is
  27.1, so CI must select 27.2.
- Free macOS runners are small (3 CPUs, 7 GB RAM) and at most 5 macOS jobs
  run at once.
- The local Mac has only the iOS 27.0 simulator runtime. The iOS 27.2 runtime
  must be installed so local and CI simulators match.
- Agent sessions run unattended (owner, 12 Dec 2026). Nothing in the
  guardrails may depend on someone answering a permission prompt.
- The owner presses merge on every pull request, after looking at the
  screenshots and the test report (owner, 12 Dec 2026). Agents never merge.
- Agents use the owner's GitHub login (`gh`). So GitHub cannot tell an agent
  from the owner; the guardrails on GitHub are checks and the owner's merge,
  not GitHub permissions.

## 4. Approaches

Where the independent review runs was the main choice.

- **A. Review on the Mac, mechanical gates on GitHub (chosen by the owner).**
  The reviewer agent runs locally on the subscription and leaves an approval
  record tied to the exact code. GitHub re-runs every mechanical gate and
  refuses the merge if the record is missing or does not match. Free. Known
  limit: an agent could in theory forge the record; hooks and permission
  rules make that hard, not impossible.
- **B. Reviewer on GitHub with the subscription token.** Strongest
  independence, but Anthropic's docs reserve subscription logins for ordinary
  use and ask shared setups to use an API key; it would also put the owner's
  login on a public repo. Rejected.
- **C. Everything local, no GitHub gate.** Nothing stops a broken merge.
  Dropped.

Dead-code detection (YAGNI) was the second choice:

- **Periphery's new free version (chosen).** Free for open-source projects;
  its GitHub setup needs no account on a public repo; `--strict` fails the
  build. It is a beta (1.0.0.beta.11, 6 Nov 2026) and its site does not
  confirm Swift 6.4 support, so it is tried first on the skeleton.
- **Fallback if that trial fails:** no machine dead-code check; the reviewer
  checks for unused code and the coverage gate makes untested code stand out.
  The fallback is decided by the trial, not by a new discussion.
- The old open-source Periphery (3.8.0) was dropped: archived, and it does not
  work with Swift 6.4 packages.

## 5. Decided design

### 5.1 Project and module structure

- The Xcode project is generated from a text file with **Tuist** (4.219.0,
  stable releases only). The generated `.xcodeproj` is not committed, so
  agents never hand-edit Xcode's project file.
- Code lives in small modules with dependencies in one direction only. The
  compiler enforces the direction, and `tuist inspect dependencies --only
  implicit` fails CI on an import that is not declared.
- Rule for the module graph: pure logic modules (dates, parsing, repeat rules,
  sorting, counts) import only Foundation. They never import SwiftUI,
  SwiftData, WidgetKit or Firebase. Storage, UI and system integrations sit
  above them. App targets (app, widget extension, share extension) are thin
  and contain only wiring.
- The exact module list is left to the builder, within that rule. The
  skeleton needs: one pure logic module, one UI module, one storage module
  (SwiftData with CloudKit, in the App Group container), the app, the widget
  extension and the share extension, plus Firebase Analytics and Crashlytics
  wired in (owner, 12 Dec 2026: from day one, so every gate meets real
  third-party code and real capabilities early).
- Before the skeleton is built, the owner provides: the Apple Developer Team
  ID, the bundle ID prefix, the iCloud (CloudKit) container ID, the App Group
  ID, and a Firebase project's `GoogleService-Info.plist` with its API key
  restricted to Firebase APIs. The builder asks for these once and does not
  invent placeholders.

### 5.2 Tools and pinned versions

All tools are pinned in `mise.toml` (mise 2026.12.6), except `swift format`,
which ships with Xcode. Versions found on 11 Dec 2026:

| Job | Tool | Version |
|---|---|---|
| Project generation, import check | Tuist | 4.219.0 |
| Formatter | `swift format` (Xcode toolchain) | 6.4.x |
| Linter | SwiftLint | 0.65.1 |
| Dead code | Periphery (periphery.pro free tier) | 1.0.0.beta.11 |
| Copy-paste finder | jscpd | 5.4.3 |
| Screenshot tests | swift-snapshot-testing (Swift package) | 1.19.7 |
| Coverage | `xcrun xccov` plus `jq` | Xcode 27.2 |
| Mutation testing | Muter (via mise `github:` backend) | 17 |
| Secret scanner | trufflehog | 3.100.1 |
| Swift and plist security scan | mobsfscan | 1.2.0 |
| Workflow security lint | zizmor | 1.33.1 |
| Test log formatting | xcbeautify | as on the runner image (3.2.1) |

Unit tests use Swift Testing. UI tests use XCTest (XCUITest), because Swift
Testing for UI tests in Xcode 27 could not be confirmed.

If a pinned tool turns out not to work with Xcode 27.2 during setup, the
builder stops and reports it; swapping a tool is a change request, not a
builder decision.

### 5.3 The gates

One entry point, `scripts/check`, with two levels. Hooks run the fast level;
the full level runs before review and on GitHub.

Fast level (target: under about 1 minute on the Mac):

1. `swift format lint --strict` on changed Swift files.
2. SwiftLint on changed files.
3. jscpd on the source tree, including its similarity mode, so copies with
   renamed variables are caught too.
4. trufflehog on staged changes, offline (no verification calls to outside
   services).
5. Unit tests of the modules touched.

Full level (adds):

6. Build every target, with warnings treated as errors and Swift 6 language
   mode (strict concurrency checking).
7. All unit tests, with coverage.
8. UI tests and screenshot tests on the iOS 27.2 simulator. On the Mac the
   screenshot tests render every screen but do not compare images (my call:
   references only match on the runner that recorded them, section 5.6).
   On GitHub they compare.
9. Coverage gate.
9a. Mutation testing with Muter on the files changed in pure logic modules
    (owner asked for it, 12 Dec 2026). Muter changes the code on purpose
    (for example `<` to `<=`); at least one test must fail for each change.
10. Periphery `--strict` (or the fallback, see section 4).
11. `tuist inspect dependencies --only implicit` and `--only redundant`
    (a module may not import what it does not declare, nor declare what it
    does not use).
12. mobsfscan.
13. Privacy manifest check: `PrivacyInfo.xcprivacy` exists for each target
    that needs one and declares the required-reason APIs used.
14. zizmor on `.github/workflows`.
15. The design checks that already exist: `python3 design/tools/lint.py` and
    `node design/tools/check_tasks.js`.

Thresholds (my calls, frozen with this document):

- SwiftLint: function body at most 40 lines, type body at most 250 lines,
  file at most 300 lines, cyclomatic complexity at most 8, nesting at most 2
  levels for types and 3 for functions, line length 120. Force unwrap,
  force try and force cast are errors. Every rule that is on is an error, not
  a warning. `swiftlint:disable` comments are not allowed (a custom rule or
  grep fails on them).
- jscpd: minimum clone size 50 tokens, threshold 0 (any clone fails).
- Coverage (my call): measured per module, only on our own modules (not
  test targets, not packages, not generated code). At least 95% line
  coverage for each pure logic module, at least 80% for each other module.
  The app and extension targets are not measured; instead they must stay
  wiring only: at most 150 lines of Swift per target, checked by the gate,
  and the reviewer rejects logic there.
- Mutation score (my call): at least 80% of mutants caught, counted over the
  changed files of pure logic modules in each pull request. Muter has no
  built-in minimum, so the gate reads Muter's JSON report with `jq`. 80%, not
  100%, because some mutants cannot be caught by any test (the changed code
  behaves the same). No nightly full run: unchanged code keeps its score.
- Screenshot matrix (my call): every iPhone screen in light and dark, English
  and Hindi. On iPhone Duo, every posture that has a design board, in light
  and dark, English.

### 5.4 TDD enforcement

A small hook of our own (tdd-guard does not support Swift):

- `scripts/test` is the only way agents run tests. It records each run's
  result (pass or fail, and which test files changed since the last commit)
  in an untracked state file.
- A PreToolUse hook on Edit and Write blocks changes to production Swift files
  unless the most recent test run failed and a test file had changed before
  it. In plain words: write a test, see it fail, then you may change the code.
- After a green run, editing production code again needs a new red run, except
  for refactoring: an edit is allowed while the last run is green only if the
  agent declares a refactor (`scripts/test --refactor` starts a refactor
  window that ends at the next run), and that run must stay green. If it
  fails, the agent may keep editing to repair what the refactor broke; it
  still cannot commit while tests fail (owner, 12 Dec 2026).
- On GitHub, a pull request that changes production code must also change
  tests (a check over the diff). This cannot prove test-first order, but it
  catches code with no test at all.
- The reviewer also checks that each test would fail without the change it
  covers.
- An agent may end its turn while the TDD state shows a deliberate red run
  (my call: for example to report a blocker). It still cannot commit with a
  failing test (section 5.8).

### 5.4a Refactoring and cleanup

- Every change follows red, green, refactor: after the test passes, the agent
  cleans up while the tests stay green. The reviewer checks that the change
  reuses existing code instead of adding something similar beside it.
- After each finished feature (a requirement area such as "Adding tasks"),
  one cleanup pass (my call): an agent sweeps the whole codebase for
  duplicate or similar code, code that now has a better home, and parts that
  grew too complex, and opens refactor pull requests through the same gates.
  Tools only find duplication; agents do the refactoring.
- Mutation testing (section 5.3, gate 9a) proves the tests are real, so the
  agent can refactor safely.

### 5.5 Independent review

- A reviewer subagent is defined in `.claude/agents/reviewer.md` with
  read-only tools (Read, Grep, Glob, and Bash limited by permission rules to
  read-only commands such as `git diff` and `scripts/check`). It starts with
  a fresh context and is told only the goal and where the change is.
- The goal is always written in the pull request description: the
  requirement IDs (for example "T3, C1") and the design boards it builds.
- Checklist the reviewer works through, every time:
  1. Does the change do what the goal says, and nothing more? (YAGNI)
  2. Is any of it already in the codebase or in the platform? (DRY, ladder:
     existing code, standard library, Apple framework, then new code)
  3. Is it the simplest thing that works? (KISS)
  4. Are responsibilities split and dependencies pointing the right way?
     (SOLID)
  5. Is every test real (fails without the change, checks behaviour, not
     implementation)?
  6. Does every new API, framework call or tool come with a cited source
     (Apple docs URL or release notes) in the pull request description?
     ("Nothing from memory.")
  7. Security checklist (section 5.7).
  8. For UI: do the screenshots match the approved design boards? Each board
     is exported once as an image to `design/screens/<Board>.png` (and again
     whenever the board changes), so the reviewer compares picture to
     picture (my call).
- The verdict is approve or reject with reasons. On reject, the writing agent
  fixes and asks for a new review; the same reviewer definition, fresh
  context.
- Approval record (my call on the details): the main session runs
  `scripts/record-review`, which writes `reviews/<branch>.md` with the
  verdict, the reviewer's summary, and a hash of the change itself: the
  `git patch-id --stable` of the diff from the merge base to the reviewed
  commit, excluding `reviews/`. On GitHub, a check recomputes that hash for
  the pull request and fails if it differs or the record is missing.
  Updating the branch from `main` without changing the diff keeps the review
  valid; any real code change needs a new review.
- Every pull request goes through this path, including Dependabot updates and
  changes to docs or design boards (my call: one path, no exceptions). For a
  Dependabot pull request, an agent checks out the branch, runs the review
  and pushes the record.
- The ruleset requires the branch to be up to date with `main` before merging,
  so GitHub's checks always ran on the code that lands. Merge method: squash.
- Hooks block writing `reviews/` by hand (only `scripts/record-review` writes
  there). Known limit, accepted: this is a guardrail against forgetting or
  skipping, not proof against a determined forger.

### 5.6 Simulator testing

- Every pull request runs UI tests and screenshot tests on GitHub's
  `xcode-27` runner with Xcode 27.2 selected and a fixed destination: one
  iPhone model and one iPhone Duo model, iOS 27.2. The exact device names are
  taken from the runner image at setup and frozen.
- Screenshot references are recorded on the GitHub runner, never on the Mac,
  because snapshots only match on the exact same simulator. Recording is a
  separate manual workflow that uploads the images as a build artifact; it
  never commits. A normal run never re-records. Flow for a new or changed
  screen (my call): push the branch, run the recording workflow, download the
  images with `gh run download`, commit them, then request the review. The
  references are part of the pull request, so the reviewer sees them and the
  owner sees them in GitHub's image diff before merging.
- Locally, `scripts/check` full level runs the same UI tests on the iOS 27.2
  simulator before the review is requested (screenshots render but are not
  compared, section 5.3).
- Result bundles (`.xcresult`) are uploaded on every run, pass or fail.

### 5.7 Security

- Secrets: trufflehog before every commit (hook) and on GitHub. GitHub secret
  scanning and push protection turned on for the repo. Firebase's
  `GoogleService-Info.plist` may be committed (Firebase says its keys are
  safe in checked-in config) but its API key is restricted to Firebase APIs
  only.
- Outside packages: exact versions, `Package.resolved` committed. Dependabot
  alerts and update pull requests on (it supports Xcode projects with Swift
  packages since March 2026). A new package needs a written reason in the
  pull request; the reviewer checks it. Firebase is the only package expected
  besides swift-snapshot-testing (test only).
- Code: mobsfscan in CI. SwiftLint custom rules: no `http://` URLs, no
  logging of task content (titles, notes, list names, places). No App
  Transport Security exceptions.
- App data: the shared store keeps iOS's default file protection ("complete
  until first user authentication") so widgets work while locked. A unit test
  proves analytics events never contain task titles, notes, list names or
  places (requirements, assumption 8).
- Privacy manifest required and checked (section 5.3, gate 13).
- GitHub Actions: actions pinned with GitHub's workflow lock file
  (`.github/workflows/actions.lock`, made by `gh actions-lock`); reusable
  workflows, if any, pinned by commit SHA. `GITHUB_TOKEN` read-only by
  default, raised per job only where needed. No `pull_request_target`.
  zizmor in CI.
- CodeQL cannot scan Swift 6.4 / Xcode 27 today (GitHub, 19 Oct 2026). It is
  not used for Swift; the reviewer's security checklist covers the gap. When
  CodeQL supports Swift 6.4, adding it is a change request.
- Reviewer security checklist: secrets, data leaving the device, logging,
  file protection, entitlements limited to what the feature needs,
  permissions requested only when needed (assumption 9), input from the share
  extension and Siri treated as untrusted.

### 5.8 Instructions and hooks for agents

- `CLAUDE.md` at the repo root, short: what the project is, the rules in one
  screen, and pointers to `docs/REQUIREMENTS.md`, this document and
  `design/BUILD.md`. Path rules in `.claude/rules/` (Swift code, tests, UI)
  load only for matching files.
- "Nothing from memory" rule: before using an API, framework feature or tool
  option, the agent reads the current official source and cites it in the
  pull request. The reviewer enforces this (checklist item 6).
- Hooks in `.claude/settings.json` (project level, apply to every session):
  - PreToolUse on Edit and Write: the TDD guard (5.4); block hand edits to
    `reviews/`.
  - PreToolUse on Bash: block `git commit` while the fast check fails; block
    `git push` and pull request creation while the full check fails or the
    review record is missing or stale; block `--no-verify`, force pushes, and
    installing tools that are not pinned in `mise.toml` (for example
    `brew install`, `curl ... | sh`).
  - PreToolUse on Bash: block `gh pr merge`, enabling auto-merge, and adding
    or removing pull request labels (the owner merges, section 3).
  - Stop: the agent cannot finish its turn while format, lint or the secret
    scan fail on its changes, or while tests fail outside a deliberate red
    run (section 5.4). The hook respects Claude Code's loop guard so it
    cannot loop forever.
- Freeze for unattended sessions (my call, because sessions run unattended
  and nobody answers a prompt): the frozen tooling files are `.claude/`,
  `.github/`, `scripts/`, `mise.toml`, the Tuist manifests' build settings,
  `.swiftlint.yml`, `.jscpd.json` and this document.
  - Locally, a PreToolUse hook on Edit, Write and Bash blocks changes to them
    unless the session was started by the owner with the environment variable
    `TICKED_TOOLING_CHANGE=1`. Agents cannot set it for the hook, because
    hooks get the environment Claude Code was started with.
  - On GitHub, a required check fails when a pull request changes a frozen
    file, unless the pull request carries the label `tooling-change`, which
    only the owner adds (agents are blocked from touching labels).
  - So a tooling change is: the owner approves a change request in chat,
    starts a session with the variable set, and labels the pull request.
- Secret files (`.env*`, `*.p12`, `*.mobileprovision`) are denied for reading.

### 5.9 GitHub settings

- A ruleset on `main`: pull request required, all gate jobs required as
  status checks, branch must be up to date, squash merge only, no force push,
  no deletion. Job names unique across workflows. No required approving
  review: the pull requests are opened under the owner's login, and GitHub
  does not let an author approve their own pull request. The owner's merge is
  the human gate.
- Every required job runs on every pull request and reports a result; a job
  with nothing to check for that pull request reports success quickly instead
  of being skipped, so no pull request waits forever (my call).
- Secret scanning and push protection on; Dependabot alerts and security
  updates on; Dependabot version updates for Swift packages and GitHub
  Actions.
- The owner's own merges also go through the ruleset (no admin bypass).

## 6. Left to the builder

- Exact module names and the skeleton's sample code, within section 5.1.
- Internals of `scripts/check`, `scripts/test`, `scripts/record-review` and
  the hook scripts (shell, kept small), and how workflows split into jobs
  (within the 5-job limit and unique job names).
- The exact simulator device names (taken from the runner image).
- Caching on GitHub (DerivedData, Swift packages), if measured to help.

## 7. Risks

1. Periphery free tier is a beta with unpublished future terms. Fallback is
   defined (section 4).
2. Muter is tried first on the skeleton. Not verified: how it behaves with a
   Tuist project (it runs mutants in parallel only for Swift packages, so it
   may be slow through `xcodebuild`) and on 3-CPU runners. Fallback if it
   does not work: xcmutate 0.18.0, which has a built-in minimum score and a
   changed-lines mode but is only weeks old. Decided by the trial.
2a. SwiftLint has no release that names Xcode 27 yet (last release Aug 2026).
   Tried first on the skeleton; if it fails, that is a change request.
3. No strong security scanner for Swift 6.4 exists today; the reviewer carries
   more of it.
4. Free runners are slow (3 CPUs); UI and screenshot tests may take long.
   Measured on the skeleton; if a full run passes about 30 minutes, the split
   of jobs is revisited.
5. Screenshot tests can be flaky across simulator updates. References are
   tied to one Xcode and one runtime; changing either means re-recording
   through the manual workflow, reviewed like code.
6. The approval record and the `tooling-change` label can be forged by a
   determined agent, because agents use the owner's GitHub login (accepted:
   these are guardrails against forgetting and drift; the owner's merge is
   the final gate).
7. Hooks only run inside Claude Code. Everything else is caught on GitHub.

## 8. Sources (checked 11 to 12 Dec 2026)

- Claude Code hooks, subagents, memory, GitHub Actions, legal:
  https://code.claude.com/docs/en/hooks,
  https://code.claude.com/docs/en/sub-agents,
  https://code.claude.com/docs/en/memory,
  https://code.claude.com/docs/en/github-actions,
  https://code.claude.com/docs/en/legal-and-compliance
- tdd-guard (no Swift): https://github.com/nizos/tdd-guard
- Runners: https://github.com/actions/runner-images,
  https://docs.github.com/en/actions/reference/runners/github-hosted-runners,
  https://docs.github.com/en/actions/reference/limits
- Tuist: https://github.com/tuist/tuist/releases/tag/4.219.0
- SwiftLint: https://github.com/realm/SwiftLint/releases/tag/0.65.1
- Periphery: https://periphery.pro/a-new-chapter,
  https://periphery.pro/docs/continuous-integration
- jscpd: https://github.com/kucherenko/jscpd
- swift-snapshot-testing:
  https://github.com/pointfreeco/swift-snapshot-testing/releases
- mise registry: https://github.com/jdx/mise/tree/main/registry
- CodeQL and Swift 6.4:
  https://blog.github.com/changelog/2026-10-19-codeql-changes-for-macos-27-xcode-27-and-swift-6-4/
- Dependabot and Xcode projects:
  https://blog.github.com/changelog/2026-03-31-dependabot-now-supports-xcode-projects-using-swiftpm-with-xcodeproj-manifests/
- Actions lock file:
  https://docs.github.com/en/actions/concepts/security/workflow-dependency-lockfiles
- Apple privacy manifest and SDK list:
  https://developer.apple.com/documentation/bundleresources/describing-use-of-required-reason-api,
  https://developer.apple.com/support/third-party-SDK-requirements/
- Firebase API keys: https://firebase.google.com/docs/projects/api-keys
- mobsfscan: https://github.com/MobSF/mobsfscan
- Muter: https://github.com/muter-mutation-testing/muter/releases/tag/17
- xcmutate (fallback): https://github.com/RyoHirota68/xcmutate
