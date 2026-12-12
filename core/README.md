# Core

Shared code, one folder per engine. Empty for now: code arrives here through the **rule of two** (see [docs/architecture.md](../docs/architecture.md)). Code is written inside a game mod first, and moves here when a second game needs it.

| Folder | Engine | Status |
|---|---|---|
| [`unity/`](unity/) | Unity (Mono and IL2CPP) | Not started |
| [`unreal/`](unreal/) | Unreal Engine 4/5 | Not started |

What each core is expected to provide, eventually:

- Loading the player profile and per-game overrides, keyed by feature ID.
- An in-game accessibility menu that is itself accessible (keyboard, controller, speech).
- Platform services behind interfaces, one backend per OS: speech output, screen and audio capture, per-user file locations, Proton detection ([decision 0004](../docs/decisions/0004-cross-platform.md)).
- Speech output through a cross-platform screen-reader bridge, plus an embedded voice that sounds the same everywhere.
- Reusable implementations of `scope: engine` features from the spec.
- Logging that the player can attach to a bug report.
