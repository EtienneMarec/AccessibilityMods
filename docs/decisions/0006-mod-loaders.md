# 0006. Each game uses its community's mod loader, behind a thin adapter

- Status: Accepted
- Date: 2026-12-12

## Context

The first game is Hollow Knight ([research note](../research/hollow-knight.md)). Its modding scene runs on the community [Modding API](https://github.com/hk-modding/api) (MIT, MonoMod-based), installed by Lumafly and distributed through ModLinks. Every Hollow Knight mod in that catalog, including the existing accessibility mods, needs it. The API v77 supports only game version 1.5.78.11833, which Steam still offers as a beta branch; the current Unity 6 build has no Modding API yet. The planned second game, Silksong, loads mods through BepInEx 5 and Thunderstore.

`core/unity/README.md` assumed BepInEx 5 and HarmonyX for every Mono game. Forcing BepInEx on Hollow Knight would cut our mod off from the loader its players already have and from the mods they already use. Forcing the Modding API on other games is impossible.

## Decision

1. **Each game uses the loader its modding community has standardized on.** Players should not need a second loader to use our mod. For Hollow Knight this is the Modding API; for Silksong and most other Unity Mono games it is BepInEx 5; for Unity IL2CPP games it is MelonLoader.
2. **Hollow Knight targets version 1.5.78.11833** (Steam beta branch `1.5.78.11833`) with Modding API v77. Each game's `mod.yaml` pins the game and loader versions it was tested with. Moving Hollow Knight to the Unity 6 build is revisited when the community API supports it.
3. **Hooks use the patching library that comes with the loader.** For Hollow Knight, that means the MonoMod hooks the API ships (`On.` and `IL.` hooks from `MMHOOK_Assembly-CSharp.dll`). For BepInEx and MelonLoader, it means HarmonyX or Harmony. We do not bundle a second patching library next to the one the loader provides.
4. **Feature code does not depend on the loader.** Only a thin entry layer touches loader types: the mod entry class, logging, settings storage location, menu registration and the patch calls. Feature logic, the player profile (keyed by feature IDs, see [architecture.md](../architecture.md)) and our accessible menu go through small interfaces of our own. Following the rule of two, the interfaces start inside `games/hollow-knight/`. They move into `core/unity/` with one adapter per loader when the second Unity game starts.
5. **Our settings menu stays our own.** A loader's built-in mod menu (such as the Modding API's Mods menu) is used only as an entry point to it. Built-in menus do not meet hard rule 6 (screen reader, large text) on their own.
6. **Distribution follows the loader.** Hollow Knight releases go through ModLinks, so Lumafly can install them. BepInEx games go through Thunderstore, and every release is also published on GitHub. For development, `tools/deploy.ps1` copies the build into the loader's mod folder. For Hollow Knight, that folder is `hollow_knight_Data/Managed/Mods/<ModName>/` (Windows and Linux); its macOS path is to verify.

## Consequences

- `core/unity` will hold one adapter per loader instead of assuming BepInEx. The first adapter interfaces are designed while building the Hollow Knight mod. They are extracted only when Silksong starts.
- The Hollow Knight mod's README tells players to switch to the beta branch and install the API through Lumafly. It also warns about Lumafly's `Assembly-CSharp.dll.v` backup when switching game versions (see the research note).
- An update of the game or the loader can break a mod. The pinned versions in `mod.yaml` say what was tested, and patches must fail safe (CLAUDE.md).
- `mod.yaml` gains the loader value `hk-modding-api`.
