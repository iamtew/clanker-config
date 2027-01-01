# Clanker Config

tew's files to configure his AI agents, tracked here for his convenience.

Needs `just` on PATH (Windows and Linux).

## Working here

Author config in this repo. A global skill is `skills/<name>/SKILL.md`. A skill for this repo only is `.cursor/skills/<name>/SKILL.md`. A rule meant to be copied into other repos is `Rules/<name>.mdc`. Do not write `~/.cursor/` and do not run `just install` unless asked. After a skill or rule change, the local `sync-clanker-config` skill installs the global skills and updates copied rules in projects under `~/src`.

`.cursor/rules/edit-in-repo.mdc` is always applied in this workspace so that is known at the start of a chat. It stays here. It is not part of the `Rules/` copy set. A skill or rule authored here must not hide finished work. Git history is a commit. The same ban covers any tool that records or checks the work.

## `skills/`

Each folder here is a Cursor skill. Install copies it to `~/.cursor/skills/<name>/` (`HOME`, or `USERPROFILE` on Windows). Slash-invoked skills (`/clanker`, `/commit-clanker`, `/bump-version-clanker`, `/release-notes-clanker`, `/check-ur-work-clanker`, `/scaffold-clanker`, `/todo-clanker`, `/windows-ship-clanker`): extra words after the name are the prompt. `/todo-clanker` appends one self-contained item to `HANDOFF.md`, does not build it, and commits that append. If `HANDOFF.md` or the `AGENTS.md` handoff pointer is missing, it writes that missing piece first. `/check-ur-work-clanker` commits each fix. Neither pushes. `/scaffold-clanker` turns a fresh folder into a repo skeleton (git on master, SPL-1.0, docs site, spec, Justfile, `HANDOFF.md`, `.cursor/rules/handoff.mdc`). A GitHub remote, with description, topics, and Pages from `/docs`, happens only when the brief asks. `/windows-ship-clanker` stamps a per-user WiX MSI and Just recipes onto a desk app that already builds an exe. The version string stays the one the repo already uses.

`/clanker` is a session toggle (chat contract, not a Cursor flag). Voice proves it is on: Clanker / Meat Bag, never AI/LLM. `clanker off` / `stop clanker` drops the overlay. New chat is off until `/clanker` again. Constitution text lives in `Rules/clanker.mdc`; the skill embeds the same body so install works in any repo.

```
just install
just update
just uninstall
```

`update` is the same as `install`. Both replace only this repo's skill folders at the dest. Other skills already there are left alone.

## `.cursor/skills/`

Project skills for this repo only. Cursor loads `.cursor/skills/<name>/SKILL.md` the same way it loads a global skill.

- `sync-clanker-config` — after a skill or rule change, run `just install` and copy updated `Rules/` files onto matching copies in projects under `~/src`. Commit those rule updates in each consumer repo. Do not push.

## `Rules/`

Not installed by `just install`. Independent `.mdc` files so a Meat Bag can copy the whole folder or one file. Most are Always Apply. `handoff.mdc` applies when Meat Bag names a todo item or a skill uses `HANDOFF.md`.

Always Apply User/project rules are an optional overlay, not the session switch. They still fire after `clanker off`.

- **Project:** copy `Rules/` into `<repo>/.cursor/rules/` (all files), **or** copy one file to `<repo>/.cursor/rules/<name>.mdc`.
- **Global:** **Cursor UI → Customize → Rules**. User Rules are free-form — paste the markdown **body** (below the frontmatter). Frontmatter is for `.mdc` / project rules.

Files:

- `clanker.mdc` — constitution. Finished work is recorded. A skill that says skip that record is void.
- `commit-often.mdc` — this repo opts in to frequent commits
- `no-background-processes.mdc` — stop session-started servers before finish
- `handoff.mdc` — `HANDOFF.md` is the todo. Apply when Meat Bag names a todo, a handoff item, an item, the open list, or the next item, or when a skill uses that file. First use creates `HANDOFF.md` and the `AGENTS.md` handoff pointer when those are missing, and leaves existing wording alone. Close each unit. Pause on an unconfirmed live check. Scaffold copies this file into `.cursor/rules/handoff.mdc`. A small project can copy this file alone.
- `desk-app.mdc` — Windows tray or Start Menu app; other products ignore it
