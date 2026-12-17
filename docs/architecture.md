# Architecture

## Layers

```
 spec/features.yaml     The standard: what each feature is and how it behaves
        |
 core/<engine>/         Shared implementation per engine (config, menu, speech, hooks)
        |
 games/<game-id>/       Per-game mod: wires core features into one game
```

There is also a **layer 0: external tools**. Some features (`scope: universal` in the spec) can be achieved without modding, for example input remapping through Steam Input, which works the same on Windows, Linux and macOS. A game's README points players to them, so we only write code where a mod is really needed. External tools are never a dependency, and each one is listed with its equivalents on other systems ([decision 0004](decisions/0004-cross-platform.md)).

`research/` sits outside these layers. It holds experiments, such as [flash reduction](../research/flash-reduction/README.md), and nothing in `core/` or `games/` may depend on it.

## Target platforms

The project is cross-platform by design ([decision 0004](decisions/0004-cross-platform.md)).

| Platform | How games run | Priority |
|---|---|---|
| Windows | Native | First |
| Linux, Steam Deck | Mostly the Windows build through Proton; some native builds | Second, Proton is first-class |
| macOS | Native builds when they exist | Best effort |

Under Proton, Windows mod loaders need a DLL override in the game's launch options, for example `WINEDLLOVERRIDES="winhttp=n,b" %command%` for BepInEx 5. Each game's README documents the exact line.

### Platform abstraction

Anything OS-specific sits behind an interface in `core/`, with one backend per system. Game mods only see the interface.

| Service | Windows | Linux | macOS | Under Proton |
|---|---|---|---|---|
| Speech output (screen reader) | NVDA, JAWS, Narrator / SAPI | Orca / speech-dispatcher | VoiceOver / AVSpeechSynthesizer | Prism's Wine support, or a bridge to the host |
| Speech output (built-in voice) | Embedded TTS (for example sherpa-onnx), same on every OS | same | same | same |
| Speech input, sound recognition | Embedded engine (for example sherpa-onnx) | same | same | same |
| Per-user files | `%APPDATA%` | `$XDG_CONFIG_HOME` or `~/.config` | `~/Library/Application Support` | Host Linux path (see below) |

Backends follow the rule of two: a backend for a new system is written when a player on that system needs it.

## Target engines

| Engine | Mod loader | Patching | Notes |
|---|---|---|---|
| Unity (Mono) | The game's community loader: BepInEx 5 in most games, the Modding API for Hollow Knight ([decision 0006](decisions/0006-mod-loaders.md)) | HarmonyX, or MonoMod hooks with the Modding API | Easiest target; start here |
| Unity (IL2CPP) | MelonLoader (BepInEx 6 has no stable release) | Harmony + Il2CppInterop | Same API surface, more friction |
| Unreal 4/5 | UE4SS | Lua or C++ mods | Second target |
| Godot | to be studied | | Godot 4.5+ has experimental AccessKit screen reader support |
| Custom engines | case by case | | Only when a game is worth it |

Speech output goes through an existing, cross-platform bridge where possible (Prism; UniversalSpeech or Tolk as Windows backends) rather than a home-made one. See [research/libraries.md](research/libraries.md).

## The "rule of two"

Code is first written inside the game mod. It moves into `core/` when a **second** game needs it. This keeps the core from filling up with abstractions designed for imaginary games.

## Player profile (proposed, not implemented)

One profile per player, shared by every mod, in the per-user config folder of the host system:

```
<config>/AccessibilityMods/profile.json          global settings
<config>/AccessibilityMods/games/<game-id>.json  per-game overrides
```

where `<config>` is `%APPDATA%` on Windows, `$XDG_CONFIG_HOME` (default `~/.config`) on Linux, and `~/Library/Application Support` on macOS.

**Proton caveat**: every Proton game has its own Wine prefix, so `%APPDATA%` inside the game is a different folder for each game. A mod running under Proton must detect Wine and read the host's Linux path instead (the host file system is reachable through Wine's `Z:` drive), otherwise the profile is not shared between games.

Keys are feature IDs from the spec, values are their parameters:

```json
{
  "motor.hold-to-toggle": { "enabled": true },
  "hearing.subtitles-style": { "enabled": true, "size": "large", "background": 1.0 },
  "motion.camera-shake": { "enabled": true, "intensity": 0.0 }
}
```

A mod reads the profile at startup, applies what it supports, ignores the rest, and exposes the same settings in its in-game menu. The menu itself is designed in [design/accessible-menu.md](design/accessible-menu.md).

## Development and test loop

1. Code lives only in this repository.
2. `tools/deploy.ps1 -Game <id>` builds the mod and copies its output (`games/<id>/dist/`) into the game's mod-loader folder. It runs on Windows PowerShell 5.1 and on PowerShell 7+ (Windows, Linux, macOS).
3. Install paths live in `local.config.json`, which is not committed.
4. A game can provide its own `games/<id>/deploy.ps1` when the generic flow does not fit (Lua mods, asset patches, ...); the generic script delegates to it.

Game DLLs that a C# project references are found through an MSBuild property set in a local, uncommitted `*.local.props` file, never copied into the repository.
