# Hollow Knight accessibility mod

Adds accessibility options to *Hollow Knight*, following the [AccessibilityMods standard](../../spec/README.md).

**Status: early development.** Options are set by editing the player profile file (see below); the in-game accessibility menu is not written yet.

## Features

| Option | What it does | Status |
|---|---|---|
| Hold to toggle (`motor.hold-to-toggle`) | Turns held actions (Focus, Nail Arts, Crystal Dash, Dream Nail) into presses | Planned |
| Camera shake (`motion.camera-shake`) | Reduces or removes camera shake (`intensity` from 0 = none to 1 = unchanged) | In progress |
| Game speed (`assist.game-speed`) | Slows the whole game down | Planned |

All options are off by default and can be combined freely.

### Settings file (temporary)

Until the in-game menu exists, options live in `AccessibilityMods/profile.json` in your user configuration folder: `%APPDATA%` on Windows, `~/.config` on Linux, `~/Library/Application Support` on macOS. The file is read when the game starts and each time you start or load a save; `ModLog.txt` says whether it was found. A ready-made example is [profile.example.json](../../profile.example.json) at the repository root:

```json
{
  "motion.camera-shake": { "enabled": true, "intensity": 0.0 }
}
```

## Install

The mod needs the community Modding API, which supports game version **1.5.78.11833** only. The current Steam version (Unity 6) is not supported yet.

1. In Steam, right-click Hollow Knight, open **Properties > Betas** and select the `1.5.78.11833` branch. Wait for the download to finish.
2. Install [Lumafly](https://github.com/TheMulhima/Lumafly) and use it to install the Modding API.
3. Copy the mod files into `hollow_knight_Data/Managed/Mods/Accessibility/` in the game folder. (Later releases will be installable from Lumafly.)
4. Start the game. The title screen lists `Accessibility` with its version in the top-left corner.

If you switched game versions before, check that Lumafly's backup file `Assembly-CSharp.dll.v` (in `hollow_knight_Data/Managed/`) matches the new version before you install the API. If you are unsure, uninstall the API in Lumafly, delete that file, use Steam's **Verify integrity of game files**, then install the API again. Otherwise disabling the API later can restore a file from the wrong version and stop the game from starting.

### Linux and Steam Deck

The game has a native Linux build, so Proton is not needed. Install path: `hollow_knight_Data/Managed/Mods/Accessibility/`. Not tested yet.

### macOS

The game has a native macOS build. The mod folder is inside the app bundle (`hollow_knight.app/Contents/Resources/Data/Managed/Mods/`, to verify). Not tested yet.

## Works well with

External tools that cover needs this mod does not. List equivalents for each system:

| Need | Windows | Linux | macOS |
|---|---|---|---|

## Tested with

| System | Game version | Store | Loader version | Date |
|---|---|---|---|---|
| Windows 11 | 1.5.78.11833 | Steam (beta branch) | Modding API 1.5.78.11833-77 | 2026-12-12 (camera shake, by the maintainer) |
