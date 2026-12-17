# Real-time flash reduction: prior art, thresholds, judges

Background for [decision 0007](../decisions/0007-flash-reduction-research.md) and the feature `photosensitivity.flash-reduction`. Checked on 2026-12-17.

**How far each claim goes.** Project descriptions come from each project's README or source. None of these tools was run for this note, and their own measurements are quoted, not confirmed. "Not found" means not found by our searches (GitHub, web), not proof of absence.

**Vocabulary.** This work is about *reducing risk*. Nothing here is a protection, a certification or a medical device.

## 1. What already exists

### Filters that act live

| Project | Where it acts | Method | License | Notes |
|---|---|---|---|---|
| [Luci0n/FlashGuard](https://github.com/Luci0n/FlashGuard) | Windows, screen capture and overlay | C++/D3D11. Detection and limiting per local zone, fully on the GPU, from current and past frames. Red handling | MIT | **Closest technically.** Alpha (0.4.0-alpha.4, 2026-09). Reports 0.831 ms median but 8.575 ms at the 99th percentile, 1080p, RTX 3060, uncontrolled load, capture and presentation excluded. Documents useful failures: speckle, trails, deformed shapes |
| [zz-plant/flash-guard](https://github.com/zz-plant/flash-guard) | Inside a web page, on its own canvas | Counts flashes on a 16x16 grid, then scales the brightness of the **whole** canvas. Engages at the second flash | Unlicense | **Closest in spirit**: it acts inside the application, without screen capture. Luminance only in the live part. The grid is read back asynchronously (2 to 3 ms), so the correction follows the measurement. Documents an on/off limit cycle that caused flashes of its own |
| [Omaaarkhan/SafeView](https://github.com/Omaaarkhan/SafeView) | Browser video players | WebGL2 limit on the speed of luminance change, plus red desaturation, after a Rust analyzer | MIT | Uses a **400 ms lookahead**: possible for a video, not for a game |
| [Tmana/flashguard](https://github.com/Tmana/flashguard) | Windows, screen capture and overlay | 128x72 grid read by the CPU, dimming overlay, or a limit on the speed of brightness change ("Smooth") | **None: nothing may be copied** | Reactive by default: its README says the first flashes pass. Its "Always on" option also limits the first one. Default area 3% of the screen |
| [alexdelifer/noflashy](https://github.com/alexdelifer/noflashy) | Linux, some Wayland compositors | 32x32 tiles from screen capture, dimming by overlay, gamma or a Hyprland plugin | **None found** | Early stage |
| [Apple Video Flashing Reduction](https://github.com/apple-aiml-research/VideoFlashingReduction) | Video playback on Apple systems | Risk computed from the average luminance of the frame, then brightness and contrast lowered | MIT | Published algorithm. The paper says risky frames cannot be mitigated before they are detected. No red rule. The repository contains a flashing sample video: do not play it |
| [FFmpeg `photosensitivity`](https://ffmpeg.org/ffmpeg-filters.html#photosensitivity) | Video files | Blends frames when badness exceeds a threshold on a coarse grid | LGPL (FFmpeg) | Names no standard, no red rule. Easy baseline |
| [Flash Guard shaders](https://www.sindenwiki.org/wiki/Flash_Guard) | Any game, through ReShade | Masks chosen flash colors | Unverified | Set by hand, no flash counting |
| [FlashGuard, arXiv 2507.19692](https://arxiv.org/abs/2507.19692v1) | Paper | Finds risky regions and darkens them | - | Unrelated to the projects above |

Game-specific mods remove flashes at the source, for example [Less Flashing Lights](https://github.com/Arwangha/LessFlashingLights) for Hollow Knight (MIT). When someone lists every effect by hand, this gives a cleaner picture than any filter. A filter is complementary: it needs no list, and it catches what the list misses.

[KDE bug 511836](https://bugs.kde.org/show_bug.cgi?id=511836) asks for such a filter in the KWin compositor. It is a wish, not an implementation.

### What is left for us

**Already done by others, so not a claim we can make:** reducing flashes live, doing it from past frames only, doing it on the GPU, doing it per zone, doing it from inside an application.

**Not found:**

1. A filter inside the rendering of a **commercial game engine** (Unity, Unreal), before display, with no screen capture or overlay, usable on Windows, Linux and macOS.
2. A filter that leaves the **game's interface** untouched because it runs before the interface is drawn.
3. A **reproducible comparison** of several causal filters on the same sequences, with judges that the authors of the filters did not write, reporting the damage done to harmless content as well as the flashes removed.

Point 3 does not depend on any game and is reached at step 5. It is the firmest contribution.

Point 2 has a cost: a flashing interface is then not covered.

## 2. Thresholds, read at the source

| | [WCAG 2.2, SC 2.3.1](https://www.w3.org/TR/WCAG22/#three-flashes-or-below-threshold) | [XAG 118](https://learn.microsoft.com/en-us/gaming/accessibility/xbox-accessibility-guidelines/118) | EA IRIS defaults |
|---|---|---|---|
| Luminance change | Pair of opposing changes of 10% or more of the maximum relative luminance | 10% | 0.1 |
| Darker state | Below 0.80 | Below 0.8 | 0.8 |
| Frequency | Fails above 3 flashes in any one second | About more than 3 per second | Fails at 7 transitions or more in one second (above 3 flashes) |
| Area | More than 0.006 steradian, that is 25% of any 10-degree field of view | About 20% or more of the **screen** | 25% of the **screen** |
| Saturated red | R/(R+G+B) at least 0.8, and a difference above 0.2 in the CIE 1976 UCS chromaticity diagram (new in 2.2) | R/(R+G+B) at least 0.8, and a change of (R-G-B)x320 above 20 (older formula) | Older formula |
| Long, weaker flashing | No rule | Mentioned as a risk | Fails at 4 to 6 transitions per second for 4 s out of 5 |
| Fine patterns | Exempt below 0.1 degree | Separate pattern rule | Separate pattern detection |

- IRIS values were read in `config/appsettings.json` at commit `6b901dee`. The last packaged release is 1.1.0 (2024-04-21) and may differ.
- XAG 118 was read on a page Microsoft now marks as archived. The current version on docs.xbox.com was not checked.
- The flash and red-flash definition in WCAG is under ["general flash and red flash thresholds"](https://www.w3.org/TR/WCAG22/#dfn-general-flash-and-red-flash-thresholds).

**The area rule is the big difference.** WCAG's own estimate of the 10-degree field is a 341x256 rectangle on a 1024x768 screen. A quarter of it is about **2.8% of the screen**, against 20% (XAG) and 25% (IRIS). A flash covering 10% of the screen fails WCAG and passes the two others. The exact share depends on screen size and viewing distance, which a mod does not know.

## 3. Judges

### EA IRIS alone is not enough

[IRIS](https://github.com/electronicarts/IRIS) (BSD-3-Clause) is the reference tool, but its luminance test is global. Reading `src/Flash.cpp` at `6b901dee`: once at least 25% of the pixels changed at all, IRIS uses the change of the **average luminance of the whole frame**. Consequences, to confirm by running it at step 3:

- 30% of the screen flashing between 0 and 0.3 moves the average by 0.09: it should pass, although each pixel changes by 30% of the maximum.
- Two halves of the screen flashing in opposite phase cancel out: it should pass.
- Small flashes are ignored by design (area rule above).
- A small strong flash plus film grain elsewhere can fail because of the grain.

A filter could therefore "pass" by flattening the average while local flashes remain. Since our filter works by zones, IRIS cannot be the only judge.

IRIS ships a Windows build of release 1.1.0, which avoids compiling OpenCV. There is also a Python port, [iris-pse-detection](https://github.com/tokoroten/iris-pse-detection) (MIT), whose author warns of small differences at the boundary.

### Second judge

[seizurecheck](https://github.com/martinfrancois/seizurecheck) (Apache-2.0, Rust, builds for Windows, Linux and macOS) follows changes per pixel and applies several rule sets, including WCAG 2.3.1 and ITU-R BT.1702-3. It is **very new** (first release 2026-12-09) and has one author, so it must prove itself at step 3 on sequences with known answers before we trust it. It counts motion as flashing, so camera pans can fail.

### Sequences with known answers

[Trace Center pse-test-media](https://github.com/traceRERC/pse-test-media) (BSD-3-Clause) generates benchmark sequences with the expected pass or fail, built near the thresholds, for luminance, red, area and flash count. It is described in [Jordan 2025](https://pmc.ncbi.nlm.nih.gov/articles/PMC12249941/). Our generator should only add what it lacks: explosion, scene change, camera motion, and the filter being switched on or off.

Its README shows that the codec matters: lossy codecs move pixel values near the thresholds. Use a lossless one (FFV1).

## 4. What a causal filter can and cannot do

Our reasoning, to be tested:

- **A reactive filter cannot stop the first flash**, because a first bright frame looks like a lamp switching on or a scene change. The thresholds tolerate three flashes per second, so passing is possible if the filter acts before the fourth.
- **An always-on limit on the speed of change** also softens the first flash, but it treats every scene change as a danger. At the 0.6 of full range per second quoted by Tmana/flashguard, black to white takes about 1.7 s. On moving images it leaves trails.
- So the question is not "can it pass?", since a black screen passes. It is **how much harmless content is damaged for a given level of reduction**.
- Panning over a high-contrast scene makes each pixel flash. The judges may not agree on it, and the expected answer must be written down before measuring.
- A filter can create flashes: when it switches on or off, when it releases too early (see zz-plant/flash-guard), or at the edge between two zones.
- The filter does not see what happens after it: interface, system overlays, HDR conversion, screen settings.

## 5. Hollow Knight, for step 7

| Point | Finding | Status |
|---|---|---|
| Unity version | 2020.2.2f1 for 1.5.78.11833, the version set by [decision 0006](../decisions/0006-mod-loaders.md). The current public build is on Unity 6000.0.61f1 and has no Modding API | Verified |
| Render pipeline | No scriptable render pipeline assembly in the public build, and `OnRenderImage` appears in the game's code: built-in pipeline | Inferred; check again on 1.5.78 |
| Interface order | The game's code names a separate `hudCamera`, so a filter on the main camera should run before the HUD | Names seen only; order to verify in game |
| Loading a shader | Compile it in an AssetBundle with a matching Unity editor, one build per graphics API (Direct3D, OpenGL or Vulkan, Metal), and load it from the mod | From general Unity knowledge; unverified |
