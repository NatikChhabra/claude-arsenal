---
name: diff-review
description: "Review a diff or pull request before merge in one pass: what it must not weaken (tests, gates, error handling), standards and spec findings kept apart, the one fact the change is safe because of proven by running code, and a findings list that drops anything without a repro. Use for 'review this PR', 'review my diff', 'is this safe to merge', 'what could this break', or before any merge or release tag."
---
# Diff review

status: beta

One reviewer, one pass, no fan-out. A review that reads well is worth nothing until its key claim has been run.
Built from gstack `review/gate-integrity.md`, pstack `blast-radius` and `interrogate`, Matt Pocock's `code-review`
and Cursor's `thermos` (all MIT, ideas rewritten), then run on a real Go CLI (Dec 2026, notes below).

## Inputs
- The diff (`git diff main...HEAD` or the PR), the issue or spec it claims to do, the repo's lint and test commands.

## Steps
1. **Run the machines first.** Formatter, vet, the linter, the tests with a count. Paste the counts, not "passed".
   Go: `gofmt -l .`, `go vet ./...`, `golangci-lint run ./...`, `go test -race -count=1 -json ./...` counted
   (see oss-release-gate step 2 for the zero-run check).
2. **Gate integrity, first, every time.** Each of these is a finding the owner decides on, never cleared by a commit
   message that says "intended":
   - a test deleted, skipped, renamed out of the run, or behind a new build tag;
   - an assertion loosened, a golden or snapshot regenerated in the same change as the code it checks;
   - a timeout, retry count or threshold raised; a lint rule or `//nolint`, `# noqa`, `@ts-ignore` added;
   - an error swallowed (`_ = f()`, empty `catch`, `if err != nil { return nil }`);
   - a placeholder (a to-do marker, an "unimplemented" panic, a stub returning success) in code that ships;
   - product code that checks whether it is under test or in CI;
   - the spec or the acceptance criteria edited so the change passes.
3. **Two lists, never merged.**
   - **Spec:** does it do what the issue asked, all of it, and nothing it was not asked to do?
   - **Standards:** correctness, error paths, concurrency, resource cleanup, naming, dead code. Only lines the diff
     touches; an old problem next to the change is a note, not a finding.
4. **Breaking surface.** A renamed or removed flag, env var, exit code, output field, config key or file path is a
   breaking change even when the code is right. List each with who it breaks (scripts, CI, docs).
5. **The one fact it is safe because of.** Most risky-looking changes are safe because of a single fact ("this only
   runs after the old binding is restored"). Name it, then push it as far down this ladder as is cheap and say where
   it stopped: 1 said so, 2 pointed at `file:line`, 3 walked the bad case and it cannot happen, 4 ran a test or script
   that calls the real code, 5 reproduced in the running program. Below 4 it is written "unproven".
6. **Drop what has no repro.** A correctness finding keeps its place only with a command and its output, or a
   `file:line` plus the exact input that breaks it. The rest go under "Unconfirmed", never mixed in.
7. **Size the merge.** One-way door (published tag, data migration, public API, a key or cert written to a server) or
   two-way door (revert is free). One-way doors need step 5 at rung 4 or higher.

## Output
- Gate integrity: each hit, or "none".
- Spec: findings. Standards: findings (Must fix / Should fix / Nit). Breaking surface: list or "none".
- Safe because: the fact, its rung, the proof pasted.
- Unconfirmed: one line each.
- Before merge: the cheapest test that would catch the real bug, with the command.

## Review before delivery
- Every Must fix has a repro or `file:line` plus input. No finding is about code the diff did not touch.
- Counts are from this turn's run.

## Notes / sources
- First real run (10 Dec 2026, a Go TLS CLI, main branch as the "diff"): 46 tests passed, 1 package with
  `[no test files]` that ships code, golangci-lint 23 issues (22 errcheck, 1 staticcheck) that CI never ran, top-level
  `--help` printing an empty "Flags:" section. Step 1 alone found all of it, which is why it comes first.
- Skipped on purpose: multi-agent review armies and second-model reviews (gstack's own eval: about 2.4x the cost);
  install Anthropic's `code-review` or `pr-review-toolkit` plugin alongside when a second opinion is worth the usage.
