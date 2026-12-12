# Architecture

## Layers

```
 spec/features.yaml     The standard: what each feature is and how it behaves
        |
 core/<engine>/         Shared implementation per engine (config, menu, speech, hooks)
        |
 games/<game-id>/       Per-game mod: wires core features into one game
```

There is also a **layer 0: external tools**. Some features (`scope: universal` in the spec) can be achieved without modding, for example color filters through ReShade or input remapping through Steam Input. A game's README points players to them, so we only write code where a mod is really needed.

## Target engines

| Engine | Mod loader | Patching | Notes |
|---|---|---|---|
| Unity (Mono) | BepInEx 5 or MelonLoader | Harmony | Easiest target; start here |
| Unity (IL2CPP) | BepInEx 6 or MelonLoader | Harmony + Il2CppInterop | Same API surface, more friction |
| Unreal 4/5 | UE4SS | Lua or C++ mods | Second target |
| Godot | to be studied | | |
| Custom engines | case by case | | Only when a game is worth it |

Speech output for screen-reader features goes through an existing bridge (Tolk, UniversalSpeech or SAPI fallback) rather than a home-made one.

## The "rule of two"

Code is first written inside the game mod. It moves into `core/` when a **second** game needs it. This keeps the core from filling up with abstractions designed for imaginary games.

## Player profile (proposed, not implemented)

One profile per player, shared by every mod:

```
%APPDATA%\AccessibilityMods\profile.json          global settings
%APPDATA%\AccessibilityMods\games\<game-id>.json  per-game overrides
```

Keys are feature IDs from the spec, values are their parameters:

```json
{
  "motor.hold-to-toggle": { "enabled": true },
  "hearing.subtitles-style": { "enabled": true, "size": "large", "background": 1.0 },
  "motion.camera-shake": { "enabled": true, "intensity": 0.0 }
}
```

A mod reads the profile at startup, applies what it supports, ignores the rest, and exposes the same settings in its in-game menu.

## Development and test loop

1. Code lives only in this repository.
2. `tools/deploy.ps1 -Game <id>` builds the mod and copies its output (`games/<id>/dist/`) into the game's mod-loader folder.
3. Install paths live in `local.config.json`, which is not committed.
4. A game can provide its own `games/<id>/deploy.ps1` when the generic flow does not fit (Lua mods, asset patches, ...); the generic script delegates to it.

Game DLLs that a C# project references are found through an MSBuild property set in a local, uncommitted `*.local.props` file, never copied into the repository.
