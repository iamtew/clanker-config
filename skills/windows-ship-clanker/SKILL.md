---
name: windows-ship-clanker
description: >-
  Stamps a per-user WiX MSI and the Just recipes that build it onto a Windows
  desk app that already builds an exe. Use only when explicitly invoked as
  windows-ship-clanker or /windows-ship-clanker. Extra words are the product
  name when the folder name is not it. The version string stays whatever the
  repo already uses.
disable-model-invocation: true
argument-hint: "[product name]"
---

# windows-ship-clanker

Slash-only. `/windows-ship-clanker` plus an optional product name. Extra words are the prompt, not `$ARGUMENTS`.

This is not a scaffold. The repo already builds a Windows exe. Do not create the app, the docs site, or a second product. Do not run `just install`.

## Stop

`packaging/*.wxs` and a `msi-only` recipe both already exist: stop. Say the ship path is already there.

No recipe writes an exe into `dist/`: stop and ask. Do not invent the app.

No `.ico`: stop and ask which png to use. Do not add an icon pipeline.

## Version

Use the one source the repo already has. Do not add a second.

- `VERSION` file: `$ver = (Get-Content VERSION -Raw).Trim()`
- else `Cargo.toml` key `version`: `$ver = ([regex]::Match((Get-Content Cargo.toml -Raw), '(?m)^version = "([^"]+)"')).Groups[1].Value; if (-not $ver) { Write-Error "no version in Cargo.toml"; exit 1 }`
- else a private `msi-version` recipe: latest numeric git tag, or `0.0.0` when the tag is missing or does not start with a digit. Strip one leading `v` only when the rest is `1.2.3`. The exe's display version may stay a longer git-describe string. The MSI gets the numeric one.

Two of these exist: ask. Do not pick.

`VERSION_LINE` below is that `$ver = ...` assignment, or `$ver = (just msi-version).Trim()` when the private recipe is the source.

## Stamp

Copy `templates/app.wxs` to `packaging/<stem>.wxs`. `<stem>` is the exe name without `.exe`.

Replace every token:

- `PRODUCT_NAME` — installer and shortcut name. Extra words, else the folder name.
- `EXE_NAME` — the built exe, including `.exe`.
- `ICON_PATH` — existing `.ico`, relative to the repo root, backslashes. `wix build` runs from the repo root.
- `UPGRADE_CODE` — new GUID from `[guid]::NewGuid()`. Never reuse one from another product. Never change it later.
- `REGISTRY_KEY` — `Software\TEW020\<ProductNoSpaces>`.
- `<!-- PAYLOAD -->` — delete it, or replace with one more `Files` line for a folder the installed exe reads beside itself (`webroot\**`). Do not ship `docs/`.

Manufacturer stays `TEW020`. Scope stays `perUser`. Install dir is `%LOCALAPPDATA%\Programs\PRODUCT_NAME`. Start Menu shortcut is on. Desktop shortcut is off (`Level="2"`).

`packaging/license.rtf`: keep the file if it exists. If not, write a short RTF that names the license and says the terms are in `LICENSE`. Do not paste a second full license.

```
{\rtf1\ansi\deff0{\fonttbl{\f0\fswiss Arial;}}\f0\fs20 LICENSE_NAME\par
\par
The terms are in the LICENSE file shipped with PRODUCT_NAME.\par
}
```

Add only the Just recipes whose names are absent. `DIST_DEP` is the recipe that fills `dist/` (`package` if that is what writes the exe there, otherwise `build`). `ZIP_PATHS` is `dist/<stem>.exe`, plus `README.md` and `LICENSE` when those files exist, plus `dist/webroot` when the wxs installs it.

```
# Per-user MSI from a fresh dist. Needs wix on PATH: dotnet tool install -g wix
msi: DIST_DEP
    @just msi-only

# MSI from an existing dist/ tree (no rebuild).
msi-only:
    if (-not (Get-Command wix -ErrorAction SilentlyContinue)) { Write-Error "wix not on PATH. Install: dotnet tool install -g wix"; exit 1 }
    VERSION_LINE; $payload = (Resolve-Path dist).Path; wix build -wx -arch x64 -ext WixToolset.UI.wixext -b "payload=$payload" -d Version=$ver -o "dist/EXE_STEM-$ver-win-x64.msi" packaging/EXE_STEM.wxs; if ($LASTEXITCODE -ne 0) { exit $LASTEXITCODE }

# zip and per-user MSI
build-dist: DIST_DEP
    VERSION_LINE; Compress-Archive -Force -Path ZIP_PATHS -DestinationPath "dist/EXE_STEM-$ver-win-x64.zip"
    @just msi-only
```

Do not install WiX. Do not turn off `-H=windowsgui` or the Rust subsystem equivalent. Do not bind a second port.
