# Flash reduction: test sequences

Experiments for `photosensitivity.flash-reduction`, following [decision 0007](../../docs/decisions/0007-flash-reduction-research.md). Background and sources: [research note](../../docs/research/flash-reduction.md).

> **Warning: risk of seizures.** Most of these sequences are made to exceed the limits used against photosensitive seizures. They are data for programs. Do not watch them, do not share them, do not publish them. Calmer files are not safe either.

Nothing here displays an image. The OpenCV build we install has no window support at all.

## Use

Python 3.11 or later, on Windows, Linux or macOS. From this folder:

```
python -m venv .venv
.venv/Scripts/python -m pip install -r requirements.txt    (Windows)
.venv/bin/python -m pip install -r requirements.txt        (Linux, macOS)
```

Then, with the Python of that environment:

| Command | Effect |
|---|---|
| `python generate.py --list` | Lists the sequences and their expected answers, writes nothing |
| `python generate.py` | Writes the calm sequences only, to `out/` (ignored by git) |
| `python generate.py --allow-hazardous` | Writes all of them, about 160 MB; dangerous files are named `HAZARD-DO-NOT-WATCH_...` |
| `python -m pytest` | Runs the tests, about 2 minutes |

Videos are 1024x768 at 60 fps in FFV1, a lossless codec: a lossy one would move values near the thresholds.

## Files

| File | Role |
|---|---|
| [`expected.toml`](expected.toml) | What each sequence must answer and why, committed before the generator existed |
| `flashlab/sequences.py` | Builds the images |
| `flashlab/color.py` | Luminance and chromaticity formulas of WCAG 2.2 |
| `generate.py` | Writes the videos |
| `tests/` | Checks that each sequence contains what it claims |

The tests count transitions, but **only to check the construction of the sequences**. They are not a judge: filters are judged by external tools.

## What the sequences cover

- **Controls**, one threshold at a time: number of flashes, contrast, brightness of the darker image, red, area, duration.
- **Blind spots of a judge that averages the image**: two halves in opposite phase, a large dim flash.
- **What games do**: explosions, scene cuts, fades, camera motion.
- **The filter switched on and off**: the frames where step 4 must switch it are in `expected.toml`.

Some answers are `disputed`: the rules can be read both ways. Those results are reported, never counted as right or wrong.

Not covered: fine patterns that the rules exempt, HDR, and real game footage.

## Trace Center sequences

We also use [pse-test-media](https://github.com/traceRERC/pse-test-media) (BSD-3-Clause), read and tried at commit `5ab24fec9de3c320b19d46b82bebf8731f92bd2f`. Clone it in `external/` (ignored by git). It also needs Pillow (tried with 13.0.0).

On Windows, its `make_videos.py` starts `python` by name, which can be the system Python instead of the environment's. It then reports every file as processed but writes no video. Running its scripts one by one with the right Python works. From its folder, for each JSON file:

```
<our python> generate_frames.py <file.json>
<our python> generate_video.py <file.json>
<our python> clean_up.py <file.json>
```

## Status

Step 2 of the decision is done: the sequences exist and match their description. No judge has been run on them yet, so the `iris` answers are still predictions.
