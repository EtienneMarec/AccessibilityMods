# Hollow Knight: development notes

Game-specific knowledge for working on this mod. The project-wide rules are in the root `CLAUDE.md`. Background and existing mods: [docs/research/hollow-knight.md](../../docs/research/hollow-knight.md). Loader choice: [decision 0006](../../docs/decisions/0006-mod-loaders.md).

## Target

- Game 1.5.78.11833 (Steam beta branch `1.5.78.11833`, Unity 2020.2.2f1, Mono), Modding API `1.5.78.11833-77`.
- The current Steam build (Unity 6) is **not** supported by the API. Never install the API on it.

## Build and deploy

- One-time: copy `src/GameDir.local.props.example` to `src/GameDir.local.props` and set `GameDir`; add a `hollow-knight` entry to the root `local.config.json` with `pluginDir` = `hollow_knight_Data/Managed/Mods/Accessibility`.
- Build: `dotnet build games/hollow-knight/src/HollowKnightAccessibility -c Debug` (output in `games/hollow-knight/dist/`).
- Deploy (from the repository root): `./tools/deploy.ps1 -Game hollow-knight`.
- Project: `net472` with `Microsoft.NETFramework.ReferenceAssemblies`, so it builds on all three systems. References `Assembly-CSharp` (patched by the API, contains the `Modding` namespace), `UnityEngine`, `UnityEngine.CoreModule` from `$(GameDir)`, never copied (`Private=false`).
- Mod log: `ModLog.txt` in the save folder (Windows: `%USERPROFILE%/AppData/LocalLow/Team Cherry/Hollow Knight/`). `Mod.Log(...)` writes there, prefixed with the class name (`[AccessibilityMod]`), not the display name. Verified in game on 2026-12-12: the mod loads and the title screen lists `Accessibility: 0.1.0`.

## Code layout

- `AccessibilityMod.cs`: the Modding API entry class (`Modding.Mod`). Loader-specific layer only (decision 0006): logging, settings location, menu entry, hook registration. Feature logic goes in separate classes behind our own interfaces.

## Game internals

Key classes and systems (input, UI, camera, audio, dialogue), with how they were found. To fill while implementing: `HeroController`, `InputHandler`, `GameCameras`, PlayMaker FSMs, `GameManager`.

## Hooks in place

| Feature ID | Patched method | Notes |
|---|---|---|

## Pitfalls

- Lumafly keeps the vanilla `Assembly-CSharp.dll` as `Assembly-CSharp.dll.v` and restores it when the API is disabled. After a game version switch, compare its hash with the fresh vanilla file before installing the API (it was correct on the maintainer's machine on 2026-12-12).
- Lumafly 3.3.0 does not check the game version before installing the API.
