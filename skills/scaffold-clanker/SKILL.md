---
name: scaffold-clanker
description: >-
  Scaffolds a fresh project folder: git init on master, SPL-1.0, a light README,
  spec/, AGENTS.md, HANDOFF.md, `.cursor/rules/handoff.mdc`, a Justfile, and a
  no-Jekyll docs site (landing plus a marked manual). Use only when explicitly
  invoked as scaffold-clanker or /scaffold-clanker. Extra words are the project
  brief. Creates a public GitHub repo with description, topics, and Pages from
  /docs only when the brief asks for a GitHub remote.
disable-model-invocation: true
argument-hint: "[project brief]"
---

# scaffold-clanker

Slash-only. `/scaffold-clanker` plus the project brief. The brief seeds every file. Do not invent product behavior, screens, or commands it did not state.

Run in the fresh folder the Meat Bag opened. Never scaffold `clanker-config`. Do not run `just install`.

## Stop before writing

Stop and ask when:

- `.git` already exists
- the folder holds anything besides `.cursor` (a README, source, license, or docs already there)
- the brief asks for a GitHub remote and `gh api user --jq .login` fails

Local git is the default. Create a GitHub remote only when the brief asks for one (GitHub repo, `gh repo`, push to GitHub). A brief that says not to is still local.

## Layout

```
README.md              light splash. points at the manual
LICENSE                SPL-1.0 text, unless the brief names another license
AGENTS.md
HANDOFF.md
.cursor/rules/handoff.mdc
Justfile               default recipe is just --list
.gitignore
.gitattributes
spec/                  how it should work. one file per concern the brief actually has
docs/index.html        landing
docs/manual.html       full manual
docs/.nojekyll
docs/css/site.css
docs/js/manual.js
docs/md/               human manual, one markdown file per page
docs/vendor/marked/    marked.min.js + LICENSE.md
```

`docs/` root is only `index.html`, `manual.html`, and `.nojekyll`. css, js, img, snd, vid, and vendor are folders. Create `img`, `snd`, or `vid` only when a file is going in. No `.gitkeep`.

Always copy `templates/handoff.mdc` to `.cursor/rules/handoff.mdc`. That file must stay identical to `Rules/handoff.mdc` in clanker-config. No other `.cursor` rule unless the brief asks for one. No credits page for MIT, BSD, ISC, or SPL. Those keep a license file next to the copy.

## Readers

Meat Bags and Clankers both have to read and change the repo. Write the skeleton that way: ordinary names, comments a person can follow, no private structure.

This is easy to drop once the skill is closed. Copy it into the project's `AGENTS.md` from the template and leave that section intact.

## Language

When the brief names a language, use the layout that language's own tool creates. Do not invent directories (`source/`, `app/code/`, a homemade `pkg/`).

- Go: `go mod init`. One binary in `cmd/<name>/main.go`. Importable packages are sibling directories. `internal/` only for code other modules must not import. Skip the unofficial project-layout tree (`pkg/`, `api/`, `build/`, empty `web/`).
- Rust: `cargo new` or `cargo new --lib`. `Cargo.toml`, `src/main.rs` and/or `src/lib.rs`. No empty workspace.
- .NET: `dotnet new` for the project kind the brief named.
- Node: `package.json` at the repo root, source where that runtime already looks.
- Python: a single module at the root for a script, or the src layout when it is a package. Do not invent `source/`.

If several layouts are normal and the brief does not pick, ask. If the brief names no language, do not add a source tree.

Add the ordinary `build`, `test`, and `run` recipes for that language, each with a comment on the line above. Add the matching `.gitignore` lines. Record the chosen tree in `AGENTS.md` in one short paragraph. The tree should build. Do not fill it with product code the brief did not spell out.

## Files

Copy from `templates/` next to this skill:

- `docs/index.html`, `docs/manual.html`, `docs/css/site.css`, `docs/js/manual.js`, `docs/.nojekyll`
- `Justfile`, `.gitignore`, `.gitattributes`, `AGENTS.md`, `HANDOFF.md`, `handoff.mdc`

Replace every `PROJECT_NAME`, `EYEBROW`, and `LEDE`. Delete the eyebrow line when the brief has no short context (platform, who it is for). Add a GitHub link only after the remote exists. If the brief names colors, put them in `:root` in `docs/css/site.css`.

`docs/js/manual.js`: replace the `pages` array. One entry per `docs/md/<id>.md`. `id` is the filename without `.md`.

Download, do not retype:

```powershell
New-Item -ItemType Directory -Force -Path docs/vendor/marked | Out-Null
Invoke-WebRequest https://cdn.jsdelivr.net/npm/marked@15.0.12/marked.min.js -OutFile docs/vendor/marked/marked.min.js
Invoke-WebRequest https://cdn.jsdelivr.net/npm/marked@15.0.12/LICENSE.md -OutFile docs/vendor/marked/LICENSE.md
```

Marked is MIT. The `LICENSE.md` beside it is the notice. Do not add `credits.md` for marked.

### Manual

`docs/md/` is the book a person reads. Landing and README stay short.

Write one markdown file per page the brief supports. A thin brief is one `overview.md`. Link pages as `other.md` (the manual script turns that into the hash). The hash is the page id, so heading anchors are not navigation.

Add `docs/md/credits.md` and a nav entry only when a vendored license requires a public credit (SIL OFL, CC-BY, an advertising clause, an Apache NOTICE that must appear in the docs). Say what it is, who holds the copyright, the version, and where the copy and license file live.

### README

Product name, one sentence, link to the manual, license line. Technical detail stays in `docs/md/`.

Local:

```markdown
# Name

One sentence.

Manual: [files](docs/md/overview.md). `just docs` serves http://localhost:8000/manual.html.

SPL-1.0. See [LICENSE](LICENSE) and <https://spl.sl0p.foo/>.
```

With GitHub, the manual link is `https://LOGIN.github.io/REPO/manual.html` plus the files link. `LOGIN` is `gh api user --jq .login`. `REPO` is the folder name unless the brief names the repo.

### spec, AGENTS, HANDOFF

`spec/` is the build contract. `spec/spec.md` is enough for one concern. Split only when the brief has separate concerns (naming, protocol, format). Add `spec/INDEX.md` only when there is more than one spec file.

`AGENTS.md`: copy `templates/AGENTS.md`. Replace `LICENSE_NAME`, `LAYOUT`, and `CONSTRAINTS`. Do not delete or rewrite `## Readers`. `LAYOUT` is the tree from the Language section, or one line that there is no source tree yet and the next session must use the language's own tool when one is chosen. `CONSTRAINTS` is the brief's platform and rules, or `None named.`

`HANDOFF.md`: copy `templates/HANDOFF.md`. Replace `GOAL` with the brief's goal, keep current state as skeleton only, replace `NEXT` with next items the brief already named. No invented backlog. Leave the close header intact.

Copy `templates/handoff.mdc` to `.cursor/rules/handoff.mdc`. Create `.cursor/rules/` if needed.

### Justfile

Keep the copied `default` and `docs` recipes. `docs` serves port 8000. Do not run it. If the Meat Bag wanted a preview and nothing is listening, one line: `localhost:8000 not listening.`

A comment on the line above every recipe, so `just --list` reads well. The Language section adds `build`, `test`, and `run` when a language is named. Other recipes only when the brief names that command.

### License

Default is SPL-1.0. Save https://spl.sl0p.foo/LICENSE as `LICENSE` (the body is `text/plain`). Do not paraphrase it.

If the brief names another license, use that license's official text instead, and use that name in the README, `AGENTS.md`, and spec. Do not also include SPL.

## Git

```powershell
git init -b master
git add -A
git status
git diff --cached
```

No `git config`. No `--no-verify`. No secrets (`.env`, keys, cookies).

One commit:

```
scaffold <folder>

- docs site, spec, agents notes, handoff rule, justfile
- license SPL-1.0
```

Subject: present tense, imperative, first letter not capitalized, no trailing period, max 50 characters. Name the other license in the bullet when it is not SPL.

Do not push.

## GitHub

Only when the brief asked. After the local commit. Public repo of the logged-in `gh` user. Repo name is the folder name unless the brief names one.

```powershell
gh repo create --public --source=. --remote=origin --push --description "One sentence from the brief."
gh repo edit --add-topic topic-one --add-topic topic-two
$repo = gh repo view --json nameWithOwner --jq .nameWithOwner
gh api --method POST "repos/$repo/pages" -f build_type=legacy -f "source[branch]=master" -f "source[path]=/docs"
```

Description is one sentence from the brief. Topics are a few lowercase words from the brief (`[a-z0-9-]`). Skip generic ones (`app`, `tool`, `project`). Skip the `gh repo edit` line when there is no real topic.

Pages uses the `/docs` folder on `master`. `.nojekyll` is already there. If the pages call fails, say so and stop. Do not delete the repo.

## Done

Tell the Meat Bag the folder, the commit subject, and either the Pages URL (`https://LOGIN.github.io/REPO/`) or that the repo is local with no remote. Do not start a server.
