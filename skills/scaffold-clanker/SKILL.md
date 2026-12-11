---
name: scaffold-clanker
description: >-
  Scaffolds a fresh project folder: git init on master, SPL-1.0, a light README,
  spec/, AGENTS.md, HANDOFF.md, a Justfile, and a no-Jekyll docs site (landing
  plus a marked manual). Use only when explicitly invoked as scaffold-clanker
  or /scaffold-clanker. Extra words are the project brief. Creates a public
  GitHub repo with description, topics, and Pages from /docs only when the
  brief asks for a GitHub remote.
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

No `src/`, package file, or `.cursor` rule unless the brief names that stack or that rule. No credits page for MIT, BSD, ISC, or SPL. Those keep a license file next to the copy.

## Files

Copy from `templates/` next to this skill:

- `docs/index.html`, `docs/manual.html`, `docs/css/site.css`, `docs/js/manual.js`, `docs/.nojekyll`
- `Justfile`, `.gitignore`, `.gitattributes`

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

`AGENTS.md`: read `HANDOFF.md` first, update it at the end of a session. `spec/` is the source of truth. Point at `docs/md/` for the human manual. Constraints and layout come from the brief. Name the license.

`HANDOFF.md`: goal from the brief, current state (skeleton only), next items the brief already named. No invented backlog.

### Justfile

Keep the copied `default` and `docs` recipes. `docs` serves port 8000. Do not run it. If the Meat Bag wanted a preview and nothing is listening, one line: `localhost:8000 not listening.`

Append a recipe only when the brief names a command. A comment on the line above every recipe, so `just --list` reads well. Add matching `.gitignore` lines for that stack (`target/`, `node_modules/`). Do not add a stack the brief did not name.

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

- docs site, spec, agents notes, justfile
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
