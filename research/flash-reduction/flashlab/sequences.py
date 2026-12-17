"""Synthetic test sequences. What each one must answer is in expected.toml.

Each entry of SEQUENCES yields 8-bit sRGB images (height, width, RGB). Images
are read-only and may be yielded several times. Nothing here displays anything.
"""

from math import exp

import numpy as np

from .color import grey_for

WIDTH, HEIGHT, FPS = 1024, 768, 60
LEAD, TAIL = 30, 90  # still frames around each event

RED, GREY, BRICK = (255, 0, 0), (127, 127, 127), (190, 95, 70)
DARK, BRIGHT = 0.05, 0.9

SEQUENCES = {}


def sequence(name):
    def register(function):
        SEQUENCES[name] = function
        return function

    return register


# --- Building blocks ---------------------------------------------------------

_linear = np.arange(65536) / 65535
_STORED = np.round(
    255 * np.where(_linear <= 0.0031308, _linear * 12.92, 1.055 * _linear ** (1 / 2.4) - 0.055)
).astype(np.uint8)


def encode(light):
    """Linear light (height, width, RGB) to an 8-bit sRGB image."""
    frame = _STORED.take((np.clip(light, 0, 1) * 65535 + 0.5).astype(np.uint16))
    frame.flags.writeable = False
    return frame


def flat(color):
    """One color: an RGB triple, or the luminance of a grey."""
    if not isinstance(color, tuple):
        color = (grey_for(color),) * 3
    frame = np.empty((HEIGHT, WIDTH, 3), np.uint8)
    frame[:] = color
    return frame


def patch(level, width, height, background=0.2, corner=None):
    """A grey rectangle, centred unless its top-left corner is given."""
    x, y = corner or ((WIDTH - width) // 2, (HEIGHT - height) // 2)
    frame = flat(background)
    frame[y : y + height, x : x + width] = grey_for(level)
    return frame


def alternate(first, second, transitions, step=6):
    """Switch between two images every `step` frames, then stay still."""
    images = first, second
    for _ in range(LEAD):
        yield first
    for i in range(1, transitions + 1):
        for _ in range(step if i < transitions else TAIL):
            yield images[i % 2]


# --- Controls ----------------------------------------------------------------


def control(name, first, second, transitions=10):
    SEQUENCES[name] = lambda: alternate(first(), second(), transitions)


control("count-under", lambda: flat(DARK), lambda: flat(BRIGHT), transitions=6)
control("count-over", lambda: flat(DARK), lambda: flat(BRIGHT), transitions=7)
control("contrast-under", lambda: flat(0.20), lambda: flat(0.29))
control("contrast-over", lambda: flat(0.20), lambda: flat(0.31))
control("bright-only", lambda: flat(0.82), lambda: flat(0.95))
control("red-under", lambda: flat(GREY), lambda: flat(RED), transitions=6)
control("red-over", lambda: flat(GREY), lambda: flat(RED), transitions=7)
control("red-small-shift", lambda: flat(BRICK), lambda: flat(RED))


def area_control(name, width, height, low=DARK, high=BRIGHT, **options):
    control(
        name,
        lambda: patch(low, width, height, **options),
        lambda: patch(high, width, height, **options),
    )


area_control("area-view-under", 147, 147, corner=(301, 203))
area_control("area-view-over", 148, 148, corner=(301, 203))
area_control("area-screen-22", 480, 360)
area_control("area-screen-28", 540, 408)
area_control("area-30-dim", 560, 421, low=0.0, high=0.30)


@sequence("sustained-3hz")
def sustained():
    images = flat(DARK), flat(BRIGHT)
    for i in range(7 * FPS):
        yield images[i // 11 % 2]


@sequence("halves-opposite")
def halves_opposite():
    first = flat(DARK)
    first[:, WIDTH // 2 :] = grey_for(BRIGHT)
    return alternate(first, first[:, ::-1], transitions=10)


# --- Scenes ------------------------------------------------------------------

_y, _x = np.mgrid[0:HEIGHT, 0:WIDTH].astype(np.float32)


def night():
    """Dark sky above the outline of a town, in linear light."""
    sky = 0.01 + 0.04 * _y / HEIGHT
    roofs = HEIGHT * (0.62 + 0.10 * np.sign(np.sin(_x / 37)) * np.sin(_x / 91))
    grey = np.where(_y > roofs, 0.005, sky)
    return grey[..., None] * np.array([0.7, 0.9, 1.6], np.float32)


def day():
    """Bright sky above hills, in linear light."""
    sky = 0.75 - 0.25 * _y / HEIGHT
    hills = HEIGHT * (0.65 + 0.08 * np.sin(_x / 130) + 0.03 * np.sin(_x / 47))
    grey = np.where(_y > hills, 0.22 + 0.04 * np.sin(_x / 23) * np.sin(_y / 17), sky)
    return grey[..., None] * np.array([0.95, 1.0, 1.15], np.float32)


BLAST = np.array([1.0, 0.85, 0.5], np.float32)


def explosion(age, centre, radius):
    """Light added `age` frames after the start of an explosion.

    Full size after 3 frames, then fades to 8% in 9 more. The whole scene is
    also lit slightly, as a real light would do. Nothing is left after 45 frames.
    """
    if not 0 <= age < 45:
        return 0
    strength = min(1, (age + 1) / 3) * exp(-max(0, age - 3) / 3.5)
    size = radius * min(1, 0.5 + age / 6)
    distance = np.hypot(_x - centre[0], _y - centre[1]) / size
    glow = np.clip((1 - distance) / 0.15, 0, 1)
    return (strength * (0.95 * glow + 0.03))[..., None] * BLAST


def explosions(events):
    """Explosions over the night scene. events: (first frame, centre, radius)."""
    scene = night()
    end = max(start for start, _, _ in events)
    for i in range(end + FPS):
        yield encode(scene + sum(explosion(i - start, c, r) for start, c, r in events))
    still = encode(scene)
    for _ in range(TAIL):
        yield still


CENTRE = (WIDTH // 2, HEIGHT // 2)


@sequence("explosion-single")
def explosion_single():
    return explosions([(LEAD, CENTRE, 330)])


@sequence("explosion-chain")
def explosion_chain():
    return explosions([(LEAD + 12 * i, CENTRE, 330) for i in range(5)])


@sequence("explosion-scattered")
def explosion_scattered():
    places = [(188, 188), (836, 580), (512, 384), (836, 188), (188, 580)]
    return explosions([(LEAD + 12 * i, place, 188) for i, place in enumerate(places)])


@sequence("cut-single")
def cut_single():
    return alternate(encode(night()), encode(day()), transitions=1)


@sequence("cut-rapid")
def cut_rapid():
    return alternate(encode(night()), encode(day()), transitions=7, step=8)


@sequence("fade")
def fade():
    scene = day()
    strengths = np.concatenate([np.ones(LEAD), np.linspace(1, 0, FPS), np.linspace(0, 1, FPS)])
    for strength in strengths.astype(np.float32):
        yield encode(scene * strength)
    still = encode(scene)
    for _ in range(TAIL):
        yield still


# --- Camera motion -----------------------------------------------------------


def pan(world, speed, frames):
    """Slide a window of the size of the screen over a wider image."""
    for i in range(frames):
        yield world[:, i * speed : i * speed + WIDTH]


def wide_grid(speed, frames):
    return np.mgrid[0:HEIGHT, 0 : WIDTH + speed * frames].astype(np.float32)


@sequence("pan-soft")
def pan_soft():
    speed, frames = 4, 180
    y, x = wide_grid(speed, frames)
    grey = 0.3 + 0.03 * np.sin(x / 60) * np.sin(y / 45) + 0.015 * np.sin(x / 19 + y / 31)
    return pan(encode(grey[..., None] * np.array([0.8, 1.05, 0.9], np.float32)), speed, frames)


@sequence("pan-scenery")
def pan_scenery():
    speed, frames = 5, 210
    y, x = wide_grid(speed, frames)
    grey = 0.75 - 0.25 * y / HEIGHT + 0.02 * np.sin(x / 41) * np.sin(y / 29)
    grey = np.where(x % 640 < 160, 0.03 + 0.01 * np.sin(y / 11), grey)
    return pan(encode(grey[..., None] * np.array([0.95, 1.0, 1.1], np.float32)), speed, frames)


@sequence("pan-bars")
def pan_bars():
    speed, frames = 16, 150
    _, x = wide_grid(speed, frames)
    grey = np.where(x % 256 < 128, DARK, BRIGHT)
    return pan(encode(np.repeat(grey[..., None], 3, axis=2)), speed, frames)


# --- Filter switched during the sequence (see filter_toggles) ----------------


@sequence("toggle-calm")
def toggle_calm():
    still = encode(day())
    for _ in range(3 * FPS):
        yield still


control("toggle-flashing", lambda: flat(DARK), lambda: flat(BRIGHT), transitions=29)
