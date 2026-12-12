# Core: Unity

Not started.

Planned stack (see [docs/research/libraries.md](../../docs/research/libraries.md)):

- Loaders ([decision 0006](../../docs/decisions/0006-mod-loaders.md)): each game uses its community's loader. Hollow Knight: the community Modding API (MonoMod hooks). Most other Mono games, including Silksong: BepInEx 5 + HarmonyX. IL2CPP games: MelonLoader (the only loader with stable IL2CPP releases as of December 2026). This folder will hold one thin adapter per loader, extracted from the Hollow Knight mod when the second Unity game starts.
- Patching: the library the loader ships (MonoMod hooks with the Modding API, HarmonyX with BepInEx, Harmony with MelonLoader).
- Speech: [AccessMods UnityAccessibilityLib](https://github.com/AccessMods/UnityAccessibilityLib) (MIT, UniversalSpeech with SAPI fallback) or Tolk (LGPL-3.0, shipped as a separate replaceable DLL). Watch Prism (MPL-2.0) as the maintained successor.
- Text hooking: Harmony postfixes on UGUI, TextMeshPro and NGUI text setters, following XUnity.AutoTranslator (MIT) as the reference implementation.
- Game references: game DLLs are referenced through a `GameDir` MSBuild property set in an uncommitted `*.local.props` file.
