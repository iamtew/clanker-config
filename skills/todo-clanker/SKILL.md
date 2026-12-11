---
name: todo-clanker
description: >-
  Adds a self-contained todo to HANDOFF.md at the repo root so a later
  Clanker can build it with no chat. Use only when explicitly invoked as
  todo-clanker or /todo-clanker. Extra words are the item to record. Do not
  implement the item.
disable-model-invocation: true
argument-hint: "[the todo]"
---

# todo-clanker

Slash-only. `/todo-clanker` plus the item. Extra words are the prompt, not `$ARGUMENTS`.

Record the item. Do not build it.

## Where

`HANDOFF.md` at the repo root. Read it, and any rule or `AGENTS.md` line that points at it, before editing.

Session notes live there. Product behavior that ships stays in the spec the file already names. Do not open a bug note, a second handoff, or a spec section for work that is not product yet.

No `HANDOFF.md`: create one with a short header (session notes, not product yet, do not implement until asked, a later Clanker has no chat) and this item. Do not invent other items.

## Before writing

A later Clanker has no chat. The item is the whole brief.

Read the code the item will name. Cite real paths and symbols. Do not invent a function, a setting key, a test file, or a command.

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

`HANDOFF.md` has the item. Nothing else changed. Do not commit or push from this skill.
