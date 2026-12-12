# Benchmark: Rayman Legends Retold

- Released: 2026-12-03 (Ubisoft)
- Source: Ubisoft's accessibility spotlight, 2026-09-22: <https://news.ubisoft.com/en-us/article/1EDh3olZPQOlu31obBGdP1/rayman-legends-retold-accessibility-spotlight>
- Written from pre-release announcements; check against the shipped game.

The design point that matters most: **every option can be toggled on its own, including in co-op**, so each player combines exactly what they need.

## Options and their mapping to the spec

| Native option (summary) | Feature ID |
|---|---|
| Fairy Blessing, Golden Heart (survival assists) | `assist.damage` |
| Autoshoot, including dragon rides | `motor.auto-fire` |
| Hold / toggle alternatives for some actions | `motor.hold-to-toggle` |
| Automatic versions of precise mechanics | `motor.auto-action` |
| High contrast mode | `vision.high-contrast` |
| Colored outlines by element role | `vision.element-highlight` |
| Adjustable HUD backgrounds | `vision.hud-background` |
| Arachnophobia mode (removes background spiders) | `phobia.content-filter` (`subjects: [spiders]`) |
| Subtitles: three sizes, background opacity, speaker names | `hearing.subtitles-style` |
| Alternative sans-serif font | `vision.readable-font` |
| Full remapping, presets, clearer input diagrams | `motor.remap` |
| Separate volume sliders (master, music, ambience, effects, voice, UI) | `hearing.volume-channels` |
| Camera shake off | `motion.camera-shake` |
| Vibration intensity | *not in spec yet* |
| Axis inversion for ride sections | *not in spec yet* |

## Gaps to add to the spec

- Vibration intensity (probably `motor.vibration` or a new `haptics` category).
- Axis inversion (part of `motor.remap` or its own feature).
- Clearer input diagrams: a documentation or UI principle rather than a feature.
