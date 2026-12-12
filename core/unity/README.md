# Core: Unity

Not started.

Planned stack (see [docs/research/libraries.md](../../docs/research/libraries.md)):

- Loader: BepInEx 5 + HarmonyX for Mono games; MelonLoader for IL2CPP games (the only loader with stable IL2CPP releases as of December 2026). Which one(s) to support is decided when the first Unity game is chosen.
- Patching: Harmony.
- Speech: [AccessMods UnityAccessibilityLib](https://github.com/AccessMods/UnityAccessibilityLib) (MIT, UniversalSpeech with SAPI fallback) or Tolk (LGPL-3.0, shipped as a separate replaceable DLL). Watch Prism (MPL-2.0) as the maintained successor.
- Text hooking: Harmony postfixes on UGUI, TextMeshPro and NGUI text setters, following XUnity.AutoTranslator (MIT) as the reference implementation.
- Game references: game DLLs are referenced through a `GameDir` MSBuild property set in an uncommitted `*.local.props` file.
