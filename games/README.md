# Games

One folder per game: `games/<game-id>/`. Create a new one by copying [`_template/`](_template/), after the game's research note in [docs/research/](../docs/research/) says go.

Each game folder contains:

| File | Purpose |
|---|---|
| `mod.yaml` | Machine-readable manifest: game, engine, tested version, loader, features and their status |
| `README.md` | For players: what the mod does, how to install, external tools that complement it |
| `CLAUDE.md` | Working notes for development: game internals, hooks, pitfalls |
| `src/` | Mod source code |
| `dist/` | Build output that `tools/deploy.ps1` copies into the game (ignored by git) |
| `deploy.ps1` | Optional: custom deployment when the generic one does not fit |

## Supported games

| Game | Engine | Features | Status |
|---|---|---|---|
| [Hollow Knight](hollow-knight/) | Unity (Mono), Modding API | 3 planned | In development (loads, no features yet) |
