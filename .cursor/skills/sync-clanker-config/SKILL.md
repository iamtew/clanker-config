---
name: sync-clanker-config
description: >-
  After a skill or rule change in clanker-config, install the global skills
  and copy updated Rules files into sibling projects under src. Use when
  skills/, Rules/, or this repo's skill or rule files change, and when asked
  to sync or update projects that use these configs.
---

# Sync clanker config

This skill lives only in this repo: `.cursor/skills/sync-clanker-config/`. It is not installed globally.

Run it after a skill or rule change lands in this repo. Also run it when Meat Bag asks to sync.

## What to update

1. Global skills: `just install` from this repo. That is allowed for this skill. Do not write `~/.cursor/` by hand.
2. Copied rules: `python .cursor/skills/sync-clanker-config/scripts/sync_rules.py`

The script scans the parent `src` folder. It updates a `.cursor/rules/<name>.mdc` file only when `<name>` matches a file in `Rules/` and the dest file is a copy of that rule. A same-name file that is a different rule is skipped. `Noisses/.cursor/rules/clanker.mdc` is that case.

Dry run: `python .cursor/skills/sync-clanker-config/scripts/sync_rules.py --dry-run`

## Git in consumer repos

Copying a rule is a done unit in that repo. Commit the updated rule files there. One commit per repo. Do not push.

- `git status` and `git diff` first
- Stage only the rule files this sync changed
- Leave unrelated dirty files unstaged
- If a dest rule file already had uncommitted edits, skip that file and report it
- Not a git repo: write the file, do not commit
- Never `git config`, `--no-verify`, `-i`, or `git add -p`
- Subject ≤50 chars: present tense, imperative, first letter not capitalized, no trailing `.`
- Body: bullets

Do not edit User Rules. Meat Bag pastes those.

## Done

Say which skill folders were installed, which rule copies changed, which files were skipped, and the commit subject in each repo.
