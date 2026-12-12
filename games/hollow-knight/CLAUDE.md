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

- `AccessibilityMod.cs`: the Modding API entry class (`Modding.Mod`). Loader-specific layer only (decision 0006): logging adapter, profile reload on `ModHooks.SavegameLoadHook` and `ModHooks.NewGameHook`.
- `Core/`: loader-independent pieces meant to move to `core/unity` later: `IModLog`, `PlayerProfile` (reads `profile.json` plus `games/hollow-knight.json` overrides, Newtonsoft.Json shipped by the API).
- `Speech/`: `ISpeech` and `PrismSpeech`, a P/Invoke binding to the Prism C API (v0.18.4). Speech test build (0.3.0): speaks one sentence at startup, whatever the backend. Only the Windows loader (`LoadLibraryW`) is written; Linux and macOS (`dlopen`) are to do.
- `Features/`: `IFeature`, `FeatureHost` (fail-safe: a throwing feature is logged and disabled for the session), one class per spec feature.
- Name clash: the game has global types such as `CameraShake`; suffix our classes with `Feature`.

## Game internals

Key classes and systems (input, UI, camera, audio, dialogue), with how they were found. To fill while implementing: `HeroController`, `InputHandler`, PlayMaker FSMs, `GameManager`.

- **Camera shake** (seen in `ModLog.txt`, 2026-12-12): `GameCameras.cameraShakeFSM` is the FSM `CameraShake` on the `CameraParent` object. It has 24 states with 15 `ShakePositionV2` actions, which share 11 distinct `Extents` values (FSM variables are shared). `GameCameras.StopCameraShake` / `ResumeCameraShake` toggle the FSM around cutscenes and transitions. Found by listing types with Mono.Cecil (`GameCameras`, `CameraShake`, `ShakePositionV2`) and by reading [ScreenShakeService](https://github.com/Emik03/ScreenShakeService) (MPL-2.0).

## Hooks in place

| Feature ID | Patched method | Notes |
|---|---|---|
| `motion.camera-shake` | `On.GameCameras.ResumeCameraShake` (re-apply after the game re-enables the FSM) | Intensity 0 disables `GameCameras.cameraShakeFSM` (as ScreenShakeService does); 0 < intensity < 1 scales the `FsmVector3` extents of `ShakePositionV2`, `ShakePosition`, `iTweenShakePosition`, `iTweenShakeRotation` actions in that FSM. Verified in game by the maintainer on 2026-12-12: no shake at 0, clearly weaker shake at 0.3. Not player-tested. |

## Pitfalls

- Lumafly keeps the vanilla `Assembly-CSharp.dll` as `Assembly-CSharp.dll.v` and restores it when the API is disabled. After a game version switch, compare its hash with the fresh vanilla file before installing the API (it was correct on the maintainer's machine on 2026-12-12).
- The Modding API loads every `*.dll` at the top of `Mods/<ModName>/` as a managed mod (non-recursive `Directory.GetFiles`). Native libraries go in `Mods/Accessibility/native/`.
- **Temporary**: `dist/native/prism.dll` (from `prism-windows-x64.zip` v0.18.4, `dynamic/release/bin/`, SHA-256 of the zip `623ab4d0...3520`) and `dist/native/prism-licenses/` (its `NOTICE` and `LICENSES`) are copied by hand, since `dist/` is not committed. A fetch script with pinned checksums comes with the speech library decision.
- Lumafly 3.3.0 does not check the game version before installing the API.
- `ModLog.txt` uses the system locale for numbers (`0,30` on a French system): format logged numbers with `CultureInfo.InvariantCulture`.
