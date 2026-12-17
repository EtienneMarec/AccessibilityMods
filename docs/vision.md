# Vision

## The problem

More and more games ship good accessibility options, but most of the catalog, including recent games, still has few or none. When options do exist, every game names, groups and implements them differently, so a player has to rediscover and reconfigure their needs in every game.

Community mods fill some gaps (mostly screen-reader support for blind players), but each one is built from scratch, for one game, with its own conventions.

## The goal

1. **An open standard of accessibility features** ([spec/features.yaml](../spec/features.yaml)): stable IDs, defined behavior, defined parameters, the same across games.
2. **Shared code per engine** ([core/](../core/)) so that a feature written once can be reused in every game on that engine.
3. **Per-game mods** ([games/](../games/)) that implement the standard and declare exactly which features they cover.
4. **A shared player profile** (long term): a player sets their needs once and finds them applied in every supported game.

## Principles

1. **Nothing about us without us.** Features are designed and validated with the people who need them. A feature is not "done" until someone who needs it has tried it. One exception: when the test itself could harm that person (flashes), measurements and a review of the design replace it ([spec](../spec/README.md#features-that-are-dangerous-to-test)).
2. **Every option is independent, off by default, and reversible.** No bundled "easy mode": players combine exactly what they need. Options should apply live when the game allows it.
3. **Our own UI is accessible.** Mod menus are navigable by keyboard and controller, announced by screen readers, and readable at large text sizes.
4. **No judgment.** Assists are not cheating. No warnings, badges or achievement locks that shame players for using them.
5. **Depth before breadth.** One game covered well beats ten games covered halfway.
6. **No single-OS dependency.** What works on one system should work on the others; where that is impossible, each system gets its own backend.
7. **Reuse and contribute before duplicating.** If a good mod or library already exists (AccessMods, Tolk, an existing per-game mod), we build on it, credit it, or contribute to it.

## Legal and ethical boundaries

- **Single-player and co-op games only** ([decision 0005](decisions/0005-coop-in-scope.md)). Never games with anti-cheat, competitive PvP, ranked modes or online leaderboards. In co-op, a feature must never degrade other players' experience.
- **No game files in the repository**: no DLLs, assets, executables or saves. Mods reference game files from the local install.
- **No DRM circumvention, no piracy.** Players must own the game.
- Mods patch the game at runtime and leave the install restorable. We follow publishers' modding policies when they publish one.

## Conditions in scope

| Category | Examples of needs |
|---|---|
| `vision` | Blindness, low vision, color vision deficiency |
| `hearing` | Deafness, hard of hearing, single-sided hearing |
| `motor` | Limited mobility, one-handed play, tremor, fatigue, pain |
| `cognition` | Attention, memory, dyslexia, processing speed |
| `photosensitivity` | Photosensitive epilepsy, migraine |
| `motion` | Motion sickness, vestibular disorders |
| `phobia` | Arachnophobia and other content-triggered distress |
| `assist` | General difficulty and timing assists that serve many of the above |

## Platforms

PC games on **Windows, Linux (including Steam Deck and Proton) and macOS**. No feature may depend on a tool or API specific to one operating system ([decision 0004](decisions/0004-cross-platform.md)).

## Out of scope (for now)

- Consoles (PC modding only).
- Hardware (adaptive controllers are supported through input remapping, not built).
- Competitive multiplayer and games with anti-cheat (see boundaries above).

## Open questions

- Licenses: MIT for code and CC BY 4.0 for documentation and the spec are proposed, not decided.
- Relationship with AccessMods: contribute to `UnityAccessibilityLib` rather than writing our own speech layer?
- Final project name.
