# 0007. Flash reduction starts as a measured research project, outside the mods

- Status: Accepted
- Date: 2026-12-17

## Context

`photosensitivity.flash-reduction` is in the spec, but nobody knows yet how well a real-time filter can do it, or what it costs in image quality and GPU time. Live filters already exist, including GPU and per-zone ones. We found none inside a commercial game engine, and no independent comparison between them ([research note](../research/flash-reduction.md)).

The repository has no place for this work. `games/` holds mods, `core/` only receives code that two games need, and `docs/research/` holds text.

The feature also breaks two assumptions of the project:

- A feature is "done" when someone who needs it has tried it. Here, trying it could trigger a seizure.
- Tests are watched on a screen. Here, the test material itself is dangerous.

## Decision

### 1. Question

How much can a filter that sees only the current and past frames reduce flashes, with no added frame of delay, and at what cost for harmless images and for the GPU?

A result is always reported as a pair: flashes removed **and** damage to harmless sequences. Passing a threshold alone proves nothing, since a black screen passes.

### 2. Where the work lives

| Content | Place |
|---|---|
| Sequence generator, filter prototypes, measurements | `research/flash-reduction/` (new top-level folder for experiments that are not mods) |
| Generated sequences and analyzer output | A git-ignored folder inside it |
| Prior art, thresholds, judges | `docs/research/flash-reduction.md` |
| Behavior and settings for the player | `docs/features/photosensitivity.flash-reduction.md`, written before step 7 |
| Hollow Knight integration | `games/hollow-knight/`, then `core/unity/` only under the rule of two |

Nothing in `games/` or `core/` may depend on `research/`.

### 3. Judges and thresholds

- The target is **WCAG 2.2, success criterion 2.3.1**, with its local area rule. XAG 118 and IRIS results are reported next to it.
- **Two external judges**: EA IRIS, and a per-pixel one (seizurecheck, if it passes step 3). IRIS compares whole-frame averages, so it cannot judge a per-zone filter alone.
- We do not write a video analyzer. The filter's own counter is never used as a judge.
- Existing sequences with known answers (Trace Center) are used first. Our generator adds only the missing cases.
- Versions of the judges, thresholds and expected answers are written down before any filter is measured.
- The filter is compared with at least a whole-image speed limit and one published method.

### 4. Safety rules

1. We say **risk reduction**. Never protection, safe, certified or medical.
2. **Nobody is asked to watch flashing content**, photosensitive or not. Many photosensitive people do not know that they are.
3. Dangerous sequences are generated locally, git-ignored, never published, never played automatically, and stored with a warning in the folder and in the file name. The generator warns and asks for an explicit option before writing them.
4. Tests run without display. Results are read as numbers, graphs and still images, never as blinking or animated ones.
5. The filter itself is tested as a possible source of flashes: switching on, switching off, release, zone edges, pause, scene change.
6. In game, the first checks use recorded output and the judges, not the eye.
7. The public video shows only content that passes both judges after encoding, and its description says so.

### 5. Exception to "tested by a player who needs it"

Proposed text for `spec/README.md`, with the same status added to the `mod.yaml` template, `docs/vision.md` (principle 1) and `CLAUDE.md`:

> **Features that are dangerous to test.** For a feature whose test could harm the person it serves (today, every `photosensitivity` feature), the status `player-tested` is not used. It is replaced by `design-reviewed`, which requires both:
>
> 1. Measurements by external analyzers on sequences with known answers, published with their failures and limits.
> 2. A review by a person concerned, or by an organization that represents them, of the behavior, settings, default values, menus and warnings. The review uses text, graphs and still images only.
>
> `design-reviewed` does not mean safe. The feature's description says that it reduces risk and does not remove it.

[outreach.md](../community/outreach.md) would state the same limit for the epilepsy and migraine communities: we ask for opinions on settings and wording, never for a test.

### 6. Changes to the spec entry

To apply when this decision is accepted: `scope` moves from `game` to `engine`, since the filter needs no knowledge of one game. The `threshold` parameter is reviewed at step 5, because `xag-118` does not name the target chosen here.

### 7. Steps

Each step needs the maintainer's agreement: test sequences, reference run of the judges, offline filter, measurements, GPU version, Hollow Knight, showcase. Step 5 (measurements) must stand on its own, with a one-page README.

## Consequences

- The result can be negative ("per-zone filtering damages camera motion too much") and still be worth publishing.
- `research/` becomes a place for other experiments, with the same rule: not a dependency of the mods.
- The speech library decision, announced earlier as the next one, takes a later number.
- Step 7 depends on the 1.5.78.11833 branch of Hollow Knight and on a matching Unity editor to compile the shader.
- A filter that skips the interface does not cover a flashing interface. The feature description must say so.
