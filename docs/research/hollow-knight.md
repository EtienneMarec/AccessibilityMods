# Hollow Knight

- Game ID: `hollow-knight`
- Developer / publisher: Team Cherry
- Engine and version: Unity, Mono scripting backend (the community API patches `Assembly-CSharp` with MonoMod). The current Steam build runs **Unity 6000.0.61f1** (read from `hollow_knight_Data/globalgamemanagers` and `hollow_knight.exe` on 2026-12-12, Steam build ID 22529139).
- Game versions: the current release moved to Unity 6 (patch 1.5.12620, dated 2026-03-27 by the [Lumafly compatibility page](https://lumafly.org/compatibility/); not cross-checked). The Modding API v77 targets the older **1.5.78.11833**, still available on Steam as a beta branch.
- Stores: Steam, GOG (PC versions are moddable; consoles cannot load mods)
- Platforms: native Windows, macOS and Linux builds
- Date of this note: 2026-12-12

## Go / no-go checks

| Check | Result |
|---|---|
| Single-player or offline mode | Yes, single-player only. Online co-op exists only through the unofficial HKMP mod. |
| No anti-cheat, no online leaderboards affected | Yes |
| Publisher modding policy | No official policy found; Team Cherry has tolerated a large modding scene for years. **To check.** |
| Mod loader works | **Only on the 1.5.78.11833 beta branch.** The community [Modding API](https://github.com/hk-modding/api) (MIT, v77, active December 2026), with Windows, macOS and Linux builds, installed by [Lumafly](https://github.com/TheMulhima/Lumafly) (GPL-3.0, installer only). v77 does not support the current Unity 6 build; Lumafly 3.3.0 does not check the game version before installing ([pull request 324](https://github.com/TheMulhima/Lumafly/pull/324), open; [pull request 302](https://github.com/TheMulhima/Lumafly/pull/302) adapts to a new API, work in progress). |
| Code readable | Yes: Mono, unobfuscated, decompilable with ILSpy or dnSpyEx |
| Game still updated | **Yes**: the Unity 6 port broke the Modding API, so updates can break hooks. Pin the tested game version in `mod.yaml`. |

## Existing accessibility

### Native options

The [Family Gaming Database](https://www.familygamingdatabase.com/accessibility/Hollow+Knight) lists 19 accessibility features, including large text, remappable controls, playable without sound and colorblind-friendly design. It lists **no difficulty or assist options**. No Can I Play That? review of the original game was found. Reviews of Silksong criticize the same lack of difficulty settings ([Access Designed via AOL](https://www.aol.com/articles/hollow-knight-silksong-reinforces-metroidvania-153000079.html), [Phenixx Gaming](https://web.phenixxgaming.com/2025/10/06/accessibility-report-card-hollow-knight-silksong)).

### Community mods

The official mod catalog ([ModLinks](https://github.com/hk-modding/modlinks), about 700 entries, read 2026-12-12) already contains many single-purpose mods that overlap with the spec. They are spread over many authors, each with its own settings, and several have no license.

| Mod | What it does | Spec feature | License | Last push |
|---|---|---|---|---|
| [ScreenShakeService](https://github.com/Emik03/ScreenShakeService) | Removes screen shake | `motion.camera-shake` | MPL-2.0 | 2024-10 |
| [Less Flashing Lights](https://github.com/Arwangha/LessFlashingLights) | Reduces flashing lights | `photosensitivity.flash-reduction` | MIT | 2026-06 |
| [LessVisualNoise](https://github.com/Acu1000/LessVisualNoise) | Reduces visual effects "for accessibility purposes" (in development) | `vision.post-effects`, `cognition.hud-declutter` | MIT | 2023-08 |
| [EdgeDetection](https://github.com/kaycodes13/HollowKnight.EdgeDetection) | Outlines gameplay-relevant elements (also exists for Silksong) | `vision.element-highlight` | none | 2026-08 |
| [BlindRadiance](https://github.com/SFGrenade/BlindRadiance) | Darkens backgrounds in selected scenes so the foreground stands out | `vision.high-contrast` | EUPL-1.2 | 2026-08 |
| [SpeedChanger](https://github.com/gGordey/SpeedChanger), [Sanic](https://github.com/fifty-six/HollowKnight.Sanic/) | Change game speed | `assist.game-speed` | none / not checked | 2025-12 |
| [ConfigurableMaskDamage](https://github.com/F1NS3N/ConfigurableMaskDamage), [EasyMode](https://github.com/homothetyhk/HollowKnight.EasyMode/) | Change damage taken, make the game easier | `assist.damage` | none | 2025-06, 2021-08 |
| [Invulnerability Indicator](https://github.com/EarlyHemisphere/HK-Invulnerability-Indicator) | Shows when the Knight is invulnerable | no ID (state feedback) | none | 2026-11 |
| [HallownestWayfinder](https://github.com/srryabouthemess/hallownest-wayfinder) | In-game route guide and pathfinding | `assist.navigation-assist`, `cognition.objective-reminder` | GPL-3.0 | 2026-08 |
| TextMasher | Auto-advances text boxes while a button is held | close to `cognition.dialogue-pacing` (inverse need) | not checked | |
| MuteBosses, NeverMuffle, NoGlow, FullSpeedAhead | Mute bosses, remove damage muffle, remove glow, remove parry slow-down | sensory comfort | not checked | |
| DebugMod | Invincibility and debug tools | `assist.damage` (as a side effect) | not checked | |

No blind-accessibility mod (screen reader, audio navigation) was found for the original game. Silksong has a Thunderstore [AccessibilityMod](https://thunderstore.io/c/hollow-knight-silksong/p/fireb0rn/AccessibilityMod/) whose features were not checked.

**What this changes:** our value is not in inventing these features. It is in (1) **one coherent mod** that follows the spec, with one accessible menu, one profile and consistent behavior, (2) **filling the gaps** below, and (3) the same features later in Silksong. Mods without a license cannot be reused as code: they are design references only, and their authors are worth contacting. MIT and MPL-2.0 code can be reused with attribution (MPL-2.0 per file).

## Gaps

Inferred from the game's mechanics and the [conditions inventory](conditions-inventory.md); to validate with players.

- **Holds and charges everywhere**: healing (Focus) is a long hold, and so are Nail Arts, Crystal Dash and Dream Nail. Nothing turns them into toggles or single presses (motor, chronic pain, fatigue).
- **Saving only at benches**: long stretches without saving are hard for players with fatigue, chronic illness or interruptions.
- **Audio-only cues**: some attacks and off-screen enemies are announced mainly by sound (deaf and hard-of-hearing players).
- **No difficulty options at all** natively, and boss fights with tight timing.
- **Spiders**: Deepnest and several enemies are spiders (arachnophobia).
- **Dense visuals and flashes** in some fights (photosensitivity, sensory overload), partly covered by existing mods.

## Candidate features

Value and effort are first estimates. "Exists" means a community mod already covers it (see above).

| Feature ID | Value for players | Effort | Notes |
|---|---|---|---|
| `motor.hold-to-toggle` | High | Medium | Focus, Nail Arts, Crystal Dash, Dream Nail. No existing mod. |
| `assist.damage` | High | Low | Exists (several mods, no license). |
| `assist.game-speed` | High | Low | Exists (Sanic, SpeedChanger). Unity `Time.timeScale`. |
| `motion.camera-shake` | Medium | Low | Exists (ScreenShakeService, MPL-2.0). |
| `photosensitivity.flash-reduction` | High for those concerned | Medium | Exists (Less Flashing Lights, MIT); check its coverage against XAG 118. |
| `vision.element-highlight` | Medium | Medium | Exists (EdgeDetection, no license). |
| `hearing.captions` / `hearing.threat-indicators` | High | High | No existing mod. Requires mapping sounds to events. |
| `assist.save-anywhere` | High | Medium | No existing mod found. Must not break save integrity. |
| `phobia.content-filter` (spiders) | Medium | High | Requires sprite replacement. No existing mod found. |
| `vision.hud-scale`, `vision.text-scale` | Medium | Medium | Partly native (large text). |
| `assist.offer-after-failure` | Medium | Low | Offer assists after repeated deaths at a boss. |
| `cognition.objective-reminder` | Medium | High | Overlaps HallownestWayfinder (GPL-3.0: reference only, or contribute upstream). |

## Technical notes

- **Loader choice**: the community Modding API is the standard for the original game. Every catalog mod uses it, it ships a built-in mod menu and has builds for all three systems, and Lumafly distributes mods through ModLinks. **Silksong uses BepInEx instead** (Thunderstore). The future `core/unity` therefore needs a thin loader adapter (Modding API and BepInEx); this is the first concrete "rule of two" case.
- **Target game version: the 1.5.78.11833 beta branch** (maintainer's choice, 2026-12-12; to be recorded in the loader decision record). The 1.5.78.11833 beta branch keeps the Modding API, the whole mod catalog and the existing accessibility mods. The current Unity 6 build has no Modding API yet, but it runs on the same Unity line as Silksong, which loads mods through BepInEx 5; whether BepInEx works on current Hollow Knight is **unverified**. Unity 6 stays an option to revisit if the community API moves to it.
- **Hooks**: MonoMod `On.`/`IL.` hooks provided by the API (for example on `HeroController` for input and damage, `GameCameras`/camera shake controllers, PlayMaker FSMs for enemy behavior).
- Key systems to map: `HeroController` (input, healing, damage), `InputHandler` (bindings), PlayMaker FSMs (most enemy and boss logic), `GameManager` (saving, scenes), audio playback for sound cues.
- **Working setup (2026-12-12, Windows, Steam)**: Steam beta branch `1.5.78.11833` (build ID 20231655, Unity 2020.2.2f1), Lumafly 3.3.0, Modding API `1.5.78.11833-77`. The maintainer launched the game: the API version shows on the title screen, the Mods menu appears in Options, and `ModLog.txt` (in `AppData/LocalLow/Team Cherry/Hollow Knight` on Windows) reports no errors.
- **Setup pitfall**: Lumafly keeps a backup of the vanilla `Assembly-CSharp.dll` as `Assembly-CSharp.dll.v` and restores it when the API is disabled. If that backup comes from another game version, disabling the API breaks the game. Before installing the API after a branch switch, compare the backup's hash with the freshly installed vanilla file (Steam "Verify integrity" restores vanilla files). Reports of broken mod setups after downgrading: [Lumafly issue 241](https://github.com/TheMulhima/Lumafly/issues/241), [issue 248](https://github.com/TheMulhima/Lumafly/issues/248).
- **Proton**: not needed, since native Linux and macOS builds exist; Proton remains an option to test.

## Decision

**Go** as the first test game. Next steps:

1. Confirm the publisher policy.
2. Target game version chosen: the 1.5.78.11833 beta branch, Modding API installed and checked in game (see Technical notes). Next, install and try the existing mods listed above to see how they behave and overlap.
3. Loader decision recorded: [decision 0006](../decisions/0006-mod-loaders.md) (Modding API, thin loader adapter extracted to `core/unity` when Silksong starts).
4. Start with features that test different parts of the architecture: `motor.hold-to-toggle` (input), `motion.camera-shake` (camera), `assist.game-speed` (engine time), plus the accessible settings menu.
5. Contact the authors of the existing accessibility mods (unlicensed ones first) before reusing any idea in depth.

## Sources

- [hk-modding/api](https://github.com/hk-modding/api) and [releases](https://github.com/hk-modding/api/releases)
- [hk-modding/modlinks](https://github.com/hk-modding/modlinks) (ModLinks.xml and ApiLinks.xml, read 2026-12-12)
- [Lumafly](https://github.com/TheMulhima/Lumafly), [Hollow Knight Wiki: Lumafly](https://hollowknight.wiki/w/Mod:Lumafly)
- [Hollow Knight Modding Docs](https://prashantmohta.github.io/ModdingDocs)
- [Lumafly: supported versions](https://lumafly.org/compatibility/), [Lumafly pull request 324](https://github.com/TheMulhima/Lumafly/pull/324), [Lumafly pull request 302](https://github.com/TheMulhima/Lumafly/pull/302) (read 2026-12-12)
- [HK speedrunning resources (version notes)](https://github.com/hk-speedrunning/HK-Resources/blob/main/README.md)
- [Family Gaming Database: Hollow Knight](https://www.familygamingdatabase.com/accessibility/Hollow+Knight)
- Mod repositories linked in the table above (licenses and last push from the GitHub API, 2026-12-12)
