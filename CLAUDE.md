# CLAUDE.md

Rules and context for Claude working in this repository. Keep this file short: it is loaded every session. Details belong in `docs/`, game-specific knowledge in `games/<id>/CLAUDE.md`.

## The project in one paragraph

A library of accessibility mods for PC games, built around **one shared standard** of features ([spec/features.yaml](spec/features.yaml)) so that every mod offers the same options with the same names and behavior. Shared code lives per engine in `core/`, one subproject per game in `games/`. Read [docs/vision.md](docs/vision.md) and [docs/architecture.md](docs/architecture.md) before any design work. The project is meant to grow very large: favor structure, consistency and written records over speed.

## Working with the maintainer

- The maintainer works alone for now and may later bring in contributors, including people with disabilities. Talk to them in **French**.
- **Everything in the repository is in English**: code, comments, docs, spec, commit messages ([decision 0002](docs/decisions/0002-english-only.md)).
- Outreach to disabled players follows [docs/community/outreach.md](docs/community/outreach.md). I may draft messages, but the maintainer posts them; never store personal or medical details about contributors in the repository.
- I cannot play the games. Before saying a feature works, ask the maintainer to test it in game, and give them clear test steps. "Builds" is not "works", and "works" is not "player-tested".

## Git

- Commit messages: English, imperative, short subject (`Add camera shake feature to hollow-knight`), optional scope prefix: `spec:`, `core/unity:`, `games/<id>:`, `docs:`, `tools:`.
- **No `Co-Authored-By` line and no Claude attribution** in commits or PR descriptions.
- Small commits, one topic each. Do not push or create remote branches without being asked.
- Remote: <https://github.com/EtienneMarec/AccessibilityMods>.
- Licenses: MIT for code, CC BY 4.0 for `docs/`, `spec/` and Markdown files ([decision 0008](docs/decisions/0008-licenses.md)).

## Hard rules (never break)

1. **No game files in the repository**: no game DLLs, executables, assets, saves or decompiled source dumps. `.gitignore` blocks binaries; only redistributable third-party libs go in a `vendor/` folder.
2. **No anti-cheat, competitive PvP, ranked or online-leaderboard games.** Co-op is in scope, but a feature must never degrade other players' experience; shared-state features need the agreement of all players or the host ([decision 0005](docs/decisions/0005-coop-in-scope.md)). No DRM circumvention.
3. **Never write into a game install folder** except through `tools/deploy.ps1` (or a game's own `deploy.ps1`), and only into the mod-loader folder.
4. **Feature IDs are permanent.** Never rename or reuse one; deprecate with `replaced_by`.
5. **Every feature is off by default and independent** of the others.
6. **Our menus must be accessible** (keyboard, controller, screen reader, large text). A feature whose settings are unreachable for its target players is not done.
7. **No dependency on a single OS** ([decision 0004](docs/decisions/0004-cross-platform.md)). Targets: Windows, Linux (Proton is first-class) and macOS. OS-specific code goes in `core/` behind an interface, one backend per system. OS tools may be documented only as alternatives, always with their equivalents on the other systems.

## The standard (spec)

- `spec/features.yaml` is the single source of truth. Mods never invent feature names: if a game needs something new, add it to the spec first (`status: draft`), then implement.
- When a feature needs more than a summary, write `docs/features/<id>.md` from the template.
- Before adding a feature, check it is not already covered under another name.
- Do not cite a guideline (`refs`) without checking its exact title; mark unverified claims as such.

## Adding a game

1. Research note first: `docs/research/<game-id>.md` from the template. Check for existing accessibility mods (Nexus, Thunderstore, AccessMods, GitHub) and prefer contributing to them over duplicating.
2. Go only if the go/no-go checks pass.
3. Copy `games/_template/` to `games/<game-id>/`, fill `mod.yaml`, `README.md`, `CLAUDE.md`.
4. Add the game to `local.config.example.json` only as an example if useful; real paths go in `local.config.json` (ignored).
5. Update the table in `games/README.md`.

## Code organization

- **Rule of two**: code starts in the game mod; it moves to `core/<engine>/` when a second game needs it. No speculative abstractions in core.
- `mod.yaml` must always reflect reality: feature list and status (`planned`, `in-progress`, `implemented`, `player-tested`, or `design-reviewed` for photosensitivity), tested game versions.
- Prefer existing, proven libraries over home-made ones. A library must support Windows, Linux and macOS (or Windows plus a working path under Proton), unless it is one backend among others. Check its license against [docs/research/libraries.md](docs/research/libraries.md) before adopting it.
- Prefer implementing a feature inside the mod (shader, embedded engine) over relying on an external tool: it then behaves the same on every system.
- Player-facing strings are localizable; English is the default.
- Photosensitivity work ([decision 0007](docs/decisions/0007-flash-reduction-research.md)): say "risk reduction", never "protection" or "safe". Never ask anyone, maintainer included, to watch flashing content. Dangerous sequences stay local, git-ignored, never played automatically.
- Patches must fail safe: if a hook target is missing (game update), log it and disable that feature, never crash the game.

## Decisions and memory

- Any choice that shapes the project (new engine support, config format, library choice, scope change) gets a numbered file in `docs/decisions/` and a row in its index. Never edit an accepted decision; supersede it.
- Knowledge about one game goes in `games/<id>/CLAUDE.md`, not here.
- When a convention in this file changes, update this file in the same commit.

## Tooling

- The maintainer's machine: Windows, PowerShell 5.1 by default (PowerShell 7 not installed).
- `tools/*.ps1` must run on both Windows PowerShell 5.1 and PowerShell 7+ on Linux and macOS: ASCII-only, `Join-Path` instead of hard-coded separators, no Windows-only cmdlets, LF line endings, `#!/usr/bin/env pwsh` shebang.
- .NET SDK available (`dotnet`). Game DLL references go through a `GameDir` MSBuild property in an uncommitted `*.local.props` file.
- Deploy: `./tools/deploy.ps1 -Game <id> [-Configuration Release] [-NoBuild]` (or `pwsh ./tools/deploy.ps1 ...` on Linux and macOS).
