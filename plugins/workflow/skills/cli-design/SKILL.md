---
name: cli-design
description: "Design or check a command-line tool so people and coding agents can run it without guessing: flags, help with real examples, exit codes, stdout vs stderr, JSON output, dry-run, idempotent re-runs, safe file writes, input parsed once at the edge. Use for 'design the CLI', 'add a command', 'check the help text', 'is this CLI agent friendly', or before a CLI release."
---
# CLI design

status: beta

From Cursor's `cli-for-agents` and pstack's idempotency and boundary principles (MIT, rewritten), plus what they
lacked (exit codes, streams, colour, secrets). Checked against a real Go CLI on 10 Dec 2026 (notes below).

## Checklist (each line is pass or a finding)
1. **Every input can be a flag.** Nothing only through a prompt. Prompts only when stdin is a terminal; `--yes` or
   `-y` skips them; without a terminal and without `--yes`, fail with the flag to add.
2. **`--help` on every command, with 2-4 real examples** that run as written. Top-level help lists commands and one line
   each; no empty sections.
3. **Errors say the fix.** Asked-for help exits 0. What failed, why, and the exact command that works. Unknown command or flag: show the
   nearest valid one and the usage line, exit 2 (or 64, documented).
4. **Exit codes are a contract** and are in `--help` and the README: 0 ok, a fixed code for "needs action", a fixed code
   for "failed". Never change one without a breaking-change note.
5. **stdout is data, stderr is talk.** Progress, warnings and colour go to stderr; `cmd > file` gives clean output.
6. **`--json`** (or `-o json`) for anything a script reads, stable field names, one object or one per line. Treat a
   renamed field as breaking.
7. **Colour obeys `NO_COLOR`** and turns off when stdout is not a terminal.
8. **`--dry-run`** for anything that writes, deletes or contacts a server: prints exactly what it would do.
9. **Idempotent re-runs.** Each step reads current state and does only what is missing; running twice gives the same
   result as once. Leftovers from a crash are recognisable (named, dated) and the next run cleans or reuses them.
10. **Safe writes.** Write to a temp file in the same folder, sync, then rename over the target. Never half a file.
    Keep the previous version until the new one is proven in use (and say where it is).
11. **Parse once at the edge.** Flags, files and env are parsed and validated in one place into a typed value; the core
    decision is a pure function of that value and the clock, tested without the network.
12. **No secrets in argv** (they show in `ps` and shell history). Take them from a file, stdin or env, and never echo
    them in errors or `--json`.
13. **Names:** `tool noun verb` or `tool verb noun`, one style for the whole tool; long flags spelled out, short ones only
    for the common few.
14. **Version:** `tool version` or `--version` prints version, commit and build date.

## Steps
1. Build it and run every command with `--help`, with no args, with a wrong flag, and with `--json`; paste outputs.
2. Walk the checklist; each finding gets the command that shows it.
3. Fix, re-run step 1, paste the after.

## Notes / sources
- First run (10 Dec 2026, a Go TLS CLI): passes 3, 4 (exit codes in help), 6, 9-10 (rollback kept), 12; top-level
  `--help` printed each command's usage with an empty "Flags:" block (fails 2); no `version` command (14); top-level `--help` exits 64 instead of 0 (help asked for is not an error, fails 3).
