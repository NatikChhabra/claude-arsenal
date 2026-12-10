---
name: oss-release-gate
description: "Gate the first public release of an open-source CLI or library (Go first, works for others): tests that really ran, lint and vuln scans in CI, a hardened CI file, reproducible signed release builds, docs that match --help, a time-to-first-success check from a clean machine, and the open-sourcing checklist (secrets, licence, security policy). Use for 'ready to launch', 'release checklist', 'set up goreleaser', 'harden CI', 'open-source this repo', or before tagging v0.1.0. Desktop and mobile apps use app-release-gate."
---
# Open-source release gate

status: beta

From gstack `ci-audit`, `test-audit`, `document-release`, `devex-review` and `review/gate-integrity.md` (MIT), Trail of
Bits' open-sourcing checklist (CC BY-SA 4.0, read, not copied), samber's Go CI skill (MIT), rewritten and run on a real
Go CLI before launch (10 Dec 2026, notes below). App releases: skill `app-release-gate`.

## Steps
1. **Secrets first.** Scan the whole history, not just HEAD (`gitleaks detect` or `trufflehog git file://.`), before the
   repo goes public. A hit means rotate the secret, then rewrite history; deleting the file is not enough.
2. **Tests really ran.** An exit code of 0 is not evidence. Count them: `go test -count=1 -json ./... | jq` (or the
   repo's runner) and write `tests ran: N` in the release notes or PR. Fail on 0. List every package that ships code
   and says `[no test files]`; each one gets a test or a written reason. A `-run` or build-tag filter that selects
   nothing fails the lane.
3. **A test earns its place.** Each test answers: what bug would it catch, would it fail if the code were wrong, is it
   faster than reading the code, does it test our code (not the library). A regression test must fail on the old code
   in its own assertion and pass on the fix; show both runs.
4. **Static checks in CI, not only locally.** Go: `gofmt -l`, `go vet`, `golangci-lint run` (pinned version),
   `govulncheck ./...`, `go test -race`, and a short `go test -fuzz` on every parser that reads untrusted input
   (certs, config, network). Fix or justify each finding; a new `//nolint` names its reason.
5. **Harden the CI file.** `permissions: contents: read` at the top and write only on the job that needs it;
   `timeout-minutes` on every job; third-party actions pinned to a full commit SHA with the tag in a comment (Dependabot
   or Renovate keeps them fresh); `persist-credentials: false` on checkout unless it pushes; no `pull_request_target`
   with checkout of the PR head; a matrix that covers every OS and arch you ship.
6. **Release builds.** GoReleaser (free OSS edition) from a tag-triggered workflow: every target OS/arch, checksums,
   SBOM, a signature (cosign keyless or the GitHub artifact attestation), changelog from commits. Tag format fixed
   (`v0.1.0`). Re-running the workflow on the same tag must not double-publish. Run `goreleaser release --snapshot
   --clean` locally or in a PR first and list the produced files.
7. **Docs match the binary.** Every flag, command and exit code in the README is in `--help` and the reverse; every
   README example runs as written (paste the run). CHANGELOG edited by hand, never regenerated. CLI rules: skill
   `cli-design`.
8. **Time to first success.** From a clean container, follow only the README: count the steps and minutes to the first
   useful result. Name the moment the user sees value. Over 5 minutes or a step that needs our help is a finding.
9. **Open-source checklist.** LICENSE file and SPDX headers if the licence asks; SECURITY.md with a private report
   route; CONTRIBUTING.md; issue templates; branch protection on main (required checks, no force-push); private
   vulnerability reporting and Dependabot alerts on; repo description, topics and social image set.
10. **One-way doors last.** The tag, the package registry push and the launch post are not revertible; they go after
    steps 1-9 pass, with the evidence in the PR.

## Output
A table in the release PR: step, command run, result (counts and file names), pass or finding.

## Notes / sources
- First run (10 Dec 2026, a Go TLS cert CLI three weeks before launch): 46 tests passed across 4 packages; 1 shipping
  package with `[no test files]` (step 2); CI ran vet and tests but no linter (golangci-lint found 23: 22 unchecked
  errors, 1 style); actions pinned by tag, no `timeout-minutes`, no release workflow or GoReleaser config (steps 5-6);
  `permissions: contents: read` and a Windows matrix already right. govulncheck not run here (the session refused
  fetching it with `go run ...@latest`; install it pinned in CI instead).
