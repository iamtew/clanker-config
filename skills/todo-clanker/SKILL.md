---
name: todo-clanker
description: >-
  Writes one self-contained todo into HANDOFF.md and stops. The item is
  for a later session, not this one. Use only when explicitly invoked as
  todo-clanker or /todo-clanker. Extra words are the item to record.
disable-model-invocation: true
argument-hint: "[the todo]"
---

# todo-clanker

Slash-only. `/todo-clanker` plus the item. Extra words are the prompt, not `$ARGUMENTS`.

This turn only writes the item down. Implementation is later, in another session, when someone asks. Do not start it here: no product code, no tests, no spec edits, no "while I'm here."

## Where

`HANDOFF.md` at the repo root. Read it, and any rule or `AGENTS.md` line that points at it, before editing.

Session notes live there. Product behavior that ships stays in the spec the file already names. Do not open a bug note, a second handoff, or a spec section for work that is not product yet.

Fill what is missing. Leave existing wording alone.

No `HANDOFF.md`: create one with this header, then this item. Do not invent other items.

```markdown
# HANDOFF

Read this file when Meat Bag asks to work on a todo, a handoff item, an item, the open list, or the next item, and when a skill that uses this file is running. A general prompt leaves this file unread. A unit is not done until this file matches the tree. When a unit lands: take it off **Open** when that list exists, rewrite the top index when this file has one, mark **Landed**, and leave a short live-check line when the item named one. Mark **Live-checked** only after Meat Bag says the check passed. When Meat Bag asks for the open list, and again before the next item, name any landed unit whose live check is still unconfirmed and wait for passed, failed, or skip for now. Rule: `.cursor/rules/handoff.mdc`.
```

No `AGENTS.md`: create it with this body.

```markdown
# AGENTS.md

Read `HANDOFF.md` when Meat Bag asks to work on a todo, a handoff item, an item from that file, the open list, or the next item, and when a skill that uses that file is running. A general prompt leaves `HANDOFF.md` unread. Close each unit in that file: off **Open** when that list exists, top index matches when that file has an index, **Landed**, and a live-check line when the item named one. Mark **Live-checked** only after Meat Bag says the check passed. When Meat Bag asks for the open list, and again before the next item, pause on any unconfirmed live check. Rule: [`.cursor/rules/handoff.mdc`](.cursor/rules/handoff.mdc).
```

`AGENTS.md` exists and does not mention `HANDOFF.md`: append that paragraph. Keep the rest of the file.

## Before writing

A later Clanker has no chat. The item is the whole brief.

Read only enough to name real paths and symbols in the note. Cite those. Do not invent a function, a setting key, a test file, or a command. Reading is not a start on the work.

Fuzzy decision (scope, the product's word for it, which surface): ask. Do not guess behavior Meat Bag did not decide.

If the work is already in the tree, do not write `Decided. Not built.` Say it shipped, in one line, and stop.

## Shape

One `##` heading. Append it. Leave other items and shipped one-liners alone unless this item changes a shared constraint.

Shared order (what ships first, what Escape does, what must not be confused with what) is one line above the items, not a paragraph buried in one of them.

Repo-wide traps (the test command, where product copy goes, do not start a second server) go in the preamble once. Item traps stay in the item.

```markdown
## <short name>

Decided. Not built.

<What exists today, with the files and symbols. What this item changes. The product's own words for it.>

**<the behavior>**

- <what a Meat Bag does, and what the desk does back>
- <the existing path this must reuse, and the trap if it does not>

**Files:** `path` (what changes there). Not `path` (leave it).

**Tests:** <the check this repo already runs, named>. <the new assertion, in the test file that already covers this surface>.

Rejected. Do not bring these back:

- <the nearby idea that is not this item>
```

`Decided. Not built.` only when Meat Bag decided and nobody should build yet. A question stays a question: say what is open, and do not write build steps.

## Self-contained

Stop when a stranger can answer, from the item alone:

- which files, and which to leave alone
- which existing symbols to reuse
- which test command, and what it must newly prove
- what was rejected

"See the chat" means it is not done. Fill the gap from the repo, or ask.

## Done

`HANDOFF.md` has the item. Commit `HANDOFF.md`, and `AGENTS.md` when this skill wrote that file. Then stop. No push. Not a git repo: stop without committing.

`git status` and `git diff` first. Never `git config`, `--no-verify`, `-i`, or `git add -p`. No amend. Never secrets. Subject ≤50: present tense, imperative, first letter not capitalized, no trailing `.`. Body: bullets.

PowerShell:

```powershell
git commit -m @"
subject line

- bullet
"@
```
