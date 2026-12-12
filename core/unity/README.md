# Core: Unity

Not started.

Planned stack:

- Loader: BepInEx 5 for Mono games, BepInEx 6 or MelonLoader for IL2CPP games. Which one(s) to support is decided when the first Unity game is chosen.
- Patching: Harmony.
- Speech: evaluate [AccessMods UnityAccessibilityLib](https://github.com/AccessMods/UnityAccessibilityLib) first, then Tolk directly.
- Game references: game DLLs are referenced through a `GameDir` MSBuild property set in an uncommitted `*.local.props` file.
