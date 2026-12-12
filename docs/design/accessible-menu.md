# Design: the accessible settings menu

- Status: Accepted by the maintainer on 2026-12-12 (answers to the open questions at the end); the speech library still needs its spike and decision
- Date: 2026-12-12
- First implementation: `games/hollow-knight/`, moved to `core/unity/` when the second Unity game starts (rule of two, [decision 0006](../decisions/0006-mod-loaders.md))

## Why

Hard rule 6 says a feature whose settings are unreachable for its target players is not done. Today the Hollow Knight mod reads `profile.json` only, so `motion.camera-shake` works but stays `in-progress`. Every later feature needs the same menu, so it is designed once, for all games.

## Requirements

The menu must be usable by:

| Player | Requirement |
|---|---|
| Keyboard only | Every action has a key; no mouse needed |
| Controller only | Every action on a standard pad (d-pad or left stick, confirm, back) |
| Mouse only | Click and scroll work too |
| Blind, screen reader user | Every focus change and value change is spoken; nothing depends on sight |
| Low vision | Large text, strong contrast, focus visible without color |
| Motor (slow, tremor, one hand) | No time limits, no holds, no double presses; key repeat can be slow |
| Cognitive | One short list per page, plain labels, a description for each item, a way back from anywhere |
| Photosensitive / vestibular | No animation, no flashing |

It also must:

- open in every game the same way and look the same, so a player learns it once;
- never crash the game (the same fail-safe rules as features);
- keep each feature off by default (hard rule 5).

## Proposed design

### 1. Structure: model, renderer, speech, game adapter

```
MenuModel      pages and items, built from feature descriptors     loader- and engine-independent
MenuNavigator  focus, value changes, back stack; emits events      loader- and engine-independent
MenuRenderer   draws the current page (Unity IMGUI)                Unity, any loader
ISpeech        Speak(text, interrupt), Stop, IsScreenReader        one backend per OS behind it
GameAdapter    how to open, pause, block game input                one per game
```

The navigator only knows "previous, next, decrease, increase, activate, back". Keyboard, controller and mouse are mapped to these actions by the renderer. This keeps a later one-switch scanning mode possible: it would only need "next" and "activate".

### 2. Content: generated from the feature list

- Top page: the categories that have at least one feature in this game (Vision, Hearing, Motor, ...), then "Menu settings", "Turn everything off" and "Close".
- Category page: one entry per feature, showing its state ("Camera shake: on, 30%").
- Feature page:
  - an "Enabled" toggle;
  - one item per spec parameter: `bool` is a toggle, `float` is a slider with fixed steps (0.1 by default), `int` is a stepper, `enum` is a list of choices;
  - "Reset to defaults".
- Labels and descriptions come from the spec (`name`, `summary`, parameter names), so every game shows the same words. They are English for now and must be localizable later. For now each feature declares its descriptor in code; a generator from `spec/features.yaml` can come later.

### 3. Behavior

- **Opening**:
  - from the loader's mod menu (the Modding API's "Mods" entry opens ours, per decision 0006);
  - from a shortcut. Proposed: `F9` on keyboard, and holding Select/View + pressing Y/Triangle on a controller. The shortcut is configurable in the profile.
- **Where it opens (v1)**: only on the title screen and in the pause menu, where the game is already paused. The opening shortcut does nothing during gameplay; `Shift+F9` (turn everything off) works at any time. Opening during gameplay (our own pause and game input blocking) comes later.
- **Input**: while the menu is open, game input is blocked so a key does not also act in the game.
- **Navigation**: Up/Down move, Left/Right change the value, Confirm toggles or opens, Back goes up one page and closes the menu from the top page. Lists wrap around. Holding a direction repeats slowly (a configurable delay, never required).
- **Changes**:
  - apply immediately, so the player can feel the effect;
  - are written to the profile at once, with a safe write (temporary file, then replace);
  - "Turn everything off" switches every feature off at once. It also has its own shortcut (proposed: `Shift+F9`), in case a feature makes the game unplayable.
- **No timeouts.** The menu never closes by itself.

### 4. Speech

- **Library**: [Prism](https://github.com/ethindp/prism) (MPL-2.0, v0.18.4).
  - It talks to the running screen reader (for example NVDA, JAWS, VoiceOver, Orca; the exact Windows backend list is unverified) or falls back to the system speech engine (SAPI or OneCore, AVSpeech, Speech Dispatcher).
  - It ships prebuilt libraries for Windows x64 and arm64, Linux x64 and arm64, and macOS universal.
  - It tells us whether the backend is a screen reader or a plain speech engine.
  - Its .NET package `Prismatoid` targets net8.0 and net10.0 only, so it cannot load in Unity Mono (`net472`). We write a small P/Invoke binding to its C API instead: about ten functions, starting with `prism_registry_create_best` and `prism_backend_output`.
  - It is shipped as a separate, unmodified library with its `NOTICE` and `LICENSES` files, as `libraries.md` requires for MPL-2.0.
- **What is spoken**:
  - on focus: label, value, kind and position, for example "Intensity, 30 percent, slider, 2 of 3";
  - on change: the new value only;
  - on opening: the page title.
  - A key (proposed: `F1` or controller Y) reads the item's description.
- **Respecting the player's setup**, as Prism's documentation asks:
  - we never change the screen reader's rate or voice;
  - we interrupt only for focus changes;
  - we use `prism_backend_output`, so braille displays get the text too.
  - Rate and voice settings are offered only when the backend is a plain speech engine.
- **Fallback**: if Prism cannot load (missing library, old glibc), the menu works silently, and the log says why.
- **Risks**:
  - Prism is still 0.x;
  - the release archives are large (the sizes of the libraries actually needed are not checked yet);
  - the macOS VoiceOver path needs the app to own a window and run loop, which a game does, but this is untested.
  
  A spike comes first (below).

### 5. Visual

- **Panel**: a dark panel (near-black, 90% opacity) centered over the game. Text is white. The focused item gets a thick yellow frame and a `>` marker, so focus never depends on color alone.
- **Text size**:
  - the menu has its own text size, set under "Menu settings";
  - it starts large: about 4% of screen height per line, roughly 43 px at 1080p;
  - it follows `vision.text-scale` if that feature is on.
- **Font**: the operating system's sans-serif through `Font.CreateDynamicFontFromOSFont` (Segoe UI or Arial on Windows, DejaVu Sans or Noto Sans on Linux, Helvetica on macOS). Bundling a readable font (Atkinson Hyperlegible, OFL) needs an asset bundle per Unity version, so it comes later with `vision.readable-font`.
- **Layout**: no animation, no transparency effects, no icons without text.

### 6. Why Unity IMGUI for drawing

| Option | For | Against |
|---|---|---|
| **Unity IMGUI (`OnGUI`), proposed** | Present in every Unity version and every loader (`UnityEngine.IMGUIModule` is in Hollow Knight), drawn from code with no assets, easy to scale, moves to `core/unity` unchanged | Plain look; we handle controller input ourselves |
| Unity UI (Canvas) built in code | Can look like the game | More code; depends on each game's UI setup and TextMeshPro version |
| The game's own menus (or the loader's) | Native look and controller handling | Game-specific, cannot move to core, and still needs hooks for speech and large text |

The menu should be clear first. A themed look can come later without changing the model.

### 7. Where the menu stores its own settings

The menu's own settings are not spec features: text size, repeat delay, shortcut keys, speech on or off, speech rate. They live under a reserved key in the profile (proposed: `"menu"`). They are shared by every game, so the menu behaves the same everywhere.

## Plan

1. **Spike, Windows**: P/Invoke Prism from the Hollow Knight mod and speak one sentence at startup. Test with NVDA running, then with no screen reader (speech engine fallback). Record the result in a decision on the speech library (the next decision number).
2. **Menu v1 in `games/hollow-knight/`**:
   - model, navigator, IMGUI renderer, keyboard and controller input, speech;
   - opening from the Mods menu and the shortcut;
   - camera shake as the first feature in it.
3. **Maintainer tests**: keyboard, controller, mouse, NVDA, and large text at 1080p and a lower resolution.
4. **Linux and macOS checks** (native builds of Hollow Knight), as soon as someone can run them.
5. **Community feedback**: blind players through the AudioGames.net forum, and others through the channels in [outreach.md](../community/outreach.md), once v1 is usable.

## Answers from the maintainer (2026-12-12)

1. **Menu speech by default**: yes, when a screen reader is detected at startup. The mod announces "Accessibility mod loaded, press F9 to open the menu", and the menu speaks. With no screen reader, the menu is silent until speech is switched on in "Menu settings". Reading the game's text (`vision.screen-reader-ui`) stays off by default.
2. **Shortcuts**: `F9` opens the menu, `Shift+F9` turns every feature off, and Select/View + Y does the same as `F9` on a controller. All three are configurable in the profile.
3. **Opening**: v1 opens on the title screen and in the pause menu only.
4. **Saving**: changes go to the shared `profile.json`. A "this game only" choice can come later.
