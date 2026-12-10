# Foundation

The full check of what this toolkit holds, why each part is here, and what was looked at and left out. Done once,
properly, on 10 Dec 2026. **Next full review: 10 Mar 2027.** Between reviews, only add something when a real task shows
a gap (GROWTH.md loop); don't re-scan the same collections.

## How to read it
- **Ours** = a skill or tool in this repo. **Alongside** = install the outside plugin next to ours; ours wins on rules.
- Every outside pack named here has a row in `registry/tools.md` (verdict, licence, recheck) or `UPGRADES.md` (what was
  taken into which skill).

## Coverage by area

### Working rules, memory and state
- **Ours:** workflow `working-rules` (decide with data, proof after reload, root cause first, simplest change that
  meets the bar), `session-start`, `session-end` (dated hand-off that replaces the last one, read/ran/assumed tags, a
  reversed list), `drift-sweep`, `context_guard` hook.
- **Alongside:** obra/superpowers (brainstorming, plans, test-first, verification).
- **Why not more:** session-memory servers and extra stores (agentcairn, vir, gstack context-save) add a second source of
  truth; one hand-off file per project is the measured pattern.

### Code quality and review
- **Ours:** workflow `diff-review` (new): gate integrity, spec vs standards, breaking surface, the one safety fact
  proven by running code, repro or drop.
- **Alongside:** Anthropic `code-review` / `pr-review-toolkit` for a second opinion when it is worth the usage.
- **Why not more:** multi-agent review armies cost about 2.4x for little gain (gstack's own eval).

### Testing
- **Ours:** working-rules 7b (red command first, regression test written red), tool-change 3 (a test earns its place),
  oss-release-gate 2-3 (counted tests, zero-run lanes fail).
- **Alongside:** superpowers test-driven-development; samber `golang-testing` for Go.

### Security
- **Ours:** `secret_guard` hook (secrets, work-losing git, piped installs), `pre-report-secrets-scan`, oss-release-gate 1
  and 4-5 (history scan, govulncheck, fuzzing, hardened CI), skill_lint supply-chain checks.
- **Alongside:** trailofbits/skills (differential review, insecure defaults, sharp edges) before a launch; samber
  `golang-security`. Trail of Bits is CC BY-SA: link to it, never paste it here.

### Go
- **Ours:** oss-release-gate (Go first), cli-design, diff-review step 1 commands.
- **Alongside:** samber/cc-skills-golang (idioms, errors, concurrency, lint, CLI, modernize), Anthropic `gopls-lsp`.
- **Why not ours:** a 45-skill MIT pack with evals is better than anything we would write; we keep only the release gate.

### Release and CI
- **Ours:** `oss-release-gate` (new: GoReleaser, checksums, SBOM, signing, pinned actions, timeouts, docs match the
  binary, time to first success), `app-release-gate` (desktop and mobile apps), marketing-studio `release-rollout`.

### CLI and developer experience
- **Ours:** `cli-design` (new, 14 checks).

### Launch, growth and copy
- **Ours:** marketing-studio (`campaign-plan`, `release-rollout`, `social-copy`, `reddit-browser`), design
  `references/copy.md` and `taste/copy-lint.mjs`, creator growth skills for video.
- **Alongside:** coreyhaines31/marketingskills; jonathimer/devmarketing-skills (Hacker News, Reddit, open-source
  marketing) for dev-tool launches. Our voice rules win over both.

### Design taste
- **Ours:** design plugin (3 directions, tokens, lint, preflight, real-browser inspector, still_check, Film mode,
  ref_compare), taste gate 2.5.
- **Alongside:** hallmark, taste-skill page kit, Anthropic frontend-design. Nothing in this check beat them.

### Research
- **Ours:** workflow `research-claims` (tags, read the whole source, bar before results, noise on every number),
  research plugin for papers.

### Skills about skills
- **Ours:** `tool-change`, `arsenal-update` (learning filter), `skill_lint.py`, `scripts/validate.py`.
- **Alongside:** Anthropic skill-creator.

## Checked on 10 Dec 2026 and not installed
- garrytan/gstack: ideas taken (UPGRADES.md); the bun runtime, browser daemon and 10-77 KB skills are too heavy, and its
  own pilot finished `/review` in 0 of 20 runs.
- mattpocock/skills, cursor/plugins (pstack, thermos, cli-for-agents, advisor, continual-learning, dyl-stack): ideas
  taken; the rest is TypeScript- or Cursor-specific or repeats superpowers.
- karpathy: no skill repo of his own; autoresearch's rules taken; llm-council needs paid APIs. The "karpathy CLAUDE.md"
  packs are third-party and already covered.
- cxuu/golang-skills: covered by samber.

## Next review (10 Mar 2027)
1. Re-check every row in `registry/tools.md` whose recheck is on or before that date (`python scripts/validate.py --due`).
2. Search once per area above for packs newer than this file; evaluate only what beats the "Ours" line.
3. Promote skills used on real work (`draft` to `beta` to `stable`) and record the work.
4. Update this file's dates.
