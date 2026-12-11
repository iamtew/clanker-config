---
name: check-ur-work-clanker
description: >-
  Re-checks the previous work for race conditions and other ass-biters, then
  runs check, change, verify for N iterations. Use only when explicitly
  invoked as check-ur-work-clanker or /check-ur-work-clanker. A number in the
  prompt (digits or words) is the iteration count. Default is 1.
disable-model-invocation: true
argument-hint: "[N iterations]"
---

# check-ur-work-clanker

Slash-only. `/check-ur-work-clanker` attaches this skill to that message. Extra words are ordinary prompt text, not `$ARGUMENTS`.

Cross the i's and dot the t's, check for things that will bite us in the ass. Check, change, verify.

## Scope

The previous work in this chat: the diff just made. If nothing was just written, the uncommitted diff.

## Iterations

Parse the activating message (skill name plus the rest of the prompt).

- Digits: `3`, `3 iterations`
- Number words: `one` through `ten`, plus `once`, `twice`, `thrice`
- Several numbers: the one tied to iterations / times / passes. If none is tied, the last number.
- No number: 1

Do all N passes. A clean pass counts.

## Each pass

1. **Check** — read the real flow. Hunt races (check-then-act, shared mutable state, async interleaving, missing await, TOCTOU) and the other ass-biters: partial failure, cleanup skipped on error, non-idempotent retry, empty/nil/boundary, and bugs the last fix introduced.
2. **Change** — smallest correct fix for what this pass found. Nothing found means no edit.
3. **Verify** — run the check that exists (test, repro). Re-read the path that changed. Do not call it verified from a re-read alone when a runnable check is there.

Each pass looks at a different surface so later passes are not a copy of the first: the change, then callers and shared state, then error and cleanup, then what the fix itself added.

## Commit

A pass that edited files commits that pass before the next one. One concern. A clean pass commits nothing.

Scope was an already-dirty diff and those paths are still dirty at the end: one commit of that reviewed diff. Do not stage unrelated paths or secrets (`.env`, credentials, keys).

`git status` and `git diff` first. Never `git config`, `--no-verify`, `-i`, or `git add -p`. No amend. No push. Not a git repo: do not commit.

Subject ≤50 chars: present tense, imperative, first letter not capitalized, no trailing `.`. Body: bullets, same style.

PowerShell:

```powershell
git commit -m @"
subject line

- bullet
"@
```

## Report

One short block per pass: found, changed, verified. Hash and subject when a commit landed.
