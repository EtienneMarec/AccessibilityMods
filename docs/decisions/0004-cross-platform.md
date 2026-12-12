# 0004. Cross-platform by design

- Status: Accepted
- Date: 2026-12-12

## Context

The first research documents often cite Windows tools (Magnifier, Live Captions, color filters, SAPI). The project should serve players on as many operating systems as possible and must not depend on any single OS.

Facts that shape this decision:

- Most Linux players, including Steam Deck users, run the Windows build of games through Proton (Wine). Windows mods for BepInEx, MelonLoader and UE4SS generally run there with a DLL override in the game's launch options.
- Mod loaders exist natively for Windows, Linux and macOS (BepInEx, MelonLoader), so mod code itself is largely OS-independent.
- Some integrations are inherently OS-specific and cannot be made identical: screen readers (NVDA and JAWS on Windows, Orca on Linux, VoiceOver on macOS), screen capture, audio capture, file locations.

## Decision

1. **No feature depends on an OS-specific tool.** OS tools may appear in documentation only as alternatives, always listed with their equivalents on the other systems.
2. **Prefer in-mod implementations** when they are feasible (for example a color filter as an in-game shader, captions from an embedded speech-recognition engine). They behave the same on every system.
3. **OS-specific code lives in `core/`, behind interfaces** (speech output, screen capture, audio capture, paths), with one backend per system. Game mods never call an OS API directly.
4. **Library selection requires Windows, Linux and macOS support**, or at least Windows plus a working path under Proton. Single-OS libraries are acceptable only as one backend among others.
5. **Proton is a first-class target.** Every mod documents how to run it under Proton and is tested there when possible.
6. **Test priority**: Windows first, then Linux and Proton (including Steam Deck), then macOS on a best-effort basis.
7. **Development tools are cross-platform**: scripts must run on both Windows PowerShell 5.1 and PowerShell 7+ (Windows, Linux, macOS), or be written as .NET tools.
8. **Per-user files use per-OS locations**, and mods running under Proton must find the real host location rather than the per-game Wine prefix (see [architecture](../architecture.md#player-profile-proposed-not-implemented)).

## Consequences

- Speech output goes through an abstraction with several backends. Prism, which supports several systems and Wine, is preferred over Windows-only Tolk as the long-term choice.
- The spec's `scope: universal` means "achievable with an external tool, preferably cross-platform", not "achievable with a Windows feature".
- Research documents written before this decision cite Windows tools as examples; they are read in light of this decision.
- Some work is multiplied by the number of backends. The rule of two still applies: a second backend is written when a player on that system needs it, not speculatively.
