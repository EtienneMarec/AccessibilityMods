# <Game Name>: development notes

Game-specific knowledge for working on this mod. The project-wide rules are in the root `CLAUDE.md`.

## Build and deploy

- Build: `dotnet build src -c Debug` (output in `dist/`)
- Deploy (from the repository root): `./tools/deploy.ps1 -Game <game-id>`
- Proton launch options: `<DLL override line>`; OS-specific behavior observed:
- Game install path: set in the root `local.config.json`, key `<game-id>`.

## Game internals

Key classes and systems (input, UI, camera, audio, dialogue), with how they were found.

## Hooks in place

| Feature ID | Patched method | Notes |
|---|---|---|

## Pitfalls

Things that broke, and why.
