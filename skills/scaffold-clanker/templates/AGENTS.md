# AGENTS.md

Read `HANDOFF.md` when Meat Bag asks to work on a todo, a handoff item, an item from that file, the open list, or the next item, and when a skill that uses that file is running. A general prompt leaves `HANDOFF.md` unread. Close each unit in that file: off **Open** when that list exists, top index matches when that file has an index, **Landed**, and a live-check line when the item named one. Mark **Live-checked** only after Meat Bag says the check passed. When Meat Bag asks for the open list, and again before the next item, pause on any unconfirmed live check. Rule: [`.cursor/rules/handoff.mdc`](.cursor/rules/handoff.mdc).

## Source of truth

`spec/` is the source of truth. Do not invent features that are not in the spec.

Human manual: `docs/md/`. Landing: `docs/index.html`.

License: LICENSE_NAME.

## Readers

Meat Bags and Clankers both read and change this repo. Write so either can maintain it without the session that created it.

Use this language's ordinary layout, the one its own tooling creates. Do not invent another structure.

Names, files, and comments should be clear without a chat transcript.

LAYOUT

## Constraints

CONSTRAINTS
