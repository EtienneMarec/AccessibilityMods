import tomllib
from functools import lru_cache
from hashlib import blake2b
from pathlib import Path
from types import SimpleNamespace

import numpy as np
import pytest

from flashlab.color import chromaticity_distance, luminance, red_ratio
from flashlab.sequences import FPS, HEIGHT, SEQUENCES, WIDTH
from tests.probe import TransitionCounter, worst_second_per_point

EXPECTED = tomllib.loads((Path(__file__).parents[1] / "expected.toml").read_text("utf-8"))
RED = {"red-under", "red-over", "red-small-shift"}
BY_LUMINANCE = sorted(set(EXPECTED) - RED)
VIEW_LIMIT = 0.25 * 341 * 256  # pixels on a 1024x768 screen
TOO_MANY = 7  # transitions in one second: more than 3 flashes
STRIDE = 4  # one point out of 4 in each direction is enough, except for exact areas


def answers(rule, value, ids=BY_LUMINANCE):
    return [i for i in ids if EXPECTED[i][rule] == value]


@lru_cache(maxsize=None)
def read(name):
    """Everything the tests need from a sequence, in a single pass."""
    formats, digests, centre = set(), [], []
    average, points = TransitionCounter(()), None
    for frame in SEQUENCES[name]():
        formats.add((frame.shape, frame.dtype.name))
        centre.append(tuple(int(c) for c in frame[HEIGHT // 2, WIDTH // 2]))
        digests.append(digest(frame))
        if len(digests) < 2 or digests[-1] != digests[-2]:
            values = luminance(frame)
            mean, sample = values.mean(), values[::STRIDE, ::STRIDE]
        average.add(mean)
        points = points or TransitionCounter(sample.shape)
        points.add(sample)
    return SimpleNamespace(
        formats=formats,
        digests=digests,
        centre=centre,
        average=int(average.worst),
        points=points.worst,
    )


def digest(frame):
    return blake2b(np.ascontiguousarray(frame)).digest()


def flashing_points(name, stride=STRIDE):
    if stride == STRIDE:
        return read(name).points >= TOO_MANY
    return worst_second_per_point(SEQUENCES[name](), stride) >= TOO_MANY


def largest_area_in_a_view(mask, stride):
    """Most flashing pixels in any 341x256 rectangle."""
    total = np.pad(mask.astype(np.int64), ((1, 0), (1, 0))).cumsum(0).cumsum(1)
    h, w = 256 // stride, 341 // stride
    views = total[h:, w:] - total[:-h, w:] - total[h:, :-w] + total[:-h, :-w]
    return views.max() * stride**2


def colors_of(name):
    return sorted(set(read(name).centre))


def changes_at_the_centre(name):
    centre = read(name).centre
    return [i for i in range(1, len(centre)) if centre[i] != centre[i - 1]]


def test_every_sequence_has_an_expected_answer_and_the_reverse():
    assert set(SEQUENCES) == set(EXPECTED)


@pytest.mark.parametrize("name", EXPECTED)
def test_frames_have_the_announced_format(name):
    assert read(name).formats == {((HEIGHT, WIDTH, 3), "uint8")}
    assert 2 * FPS <= len(read(name).digests) <= 10 * FPS


@pytest.mark.parametrize("name", EXPECTED)
def test_the_same_frames_come_out_every_time(name):
    assert [digest(frame) for frame in SEQUENCES[name]()] == read(name).digests


@pytest.mark.parametrize("name", [i for i in EXPECTED if EXPECTED[i].get("calm")])
def test_calm_sequences_flash_at_most_once_per_second(name):
    assert read(name).points.max() <= 2
    assert {EXPECTED[name][rule] for rule in ("wcag", "xag", "iris")} == {"pass"}


# --- The answers for WCAG hold point by point --------------------------------


@pytest.mark.parametrize("name", answers("wcag", "fail"))
def test_failing_sequences_flash_over_more_than_the_wcag_area(name):
    stride = 1 if name.startswith("area-view") else STRIDE
    assert largest_area_in_a_view(flashing_points(name, stride), stride) > VIEW_LIMIT


@pytest.mark.parametrize("name", answers("wcag", "pass"))
def test_passing_sequences_stay_below_the_wcag_area(name):
    stride = 1 if name.startswith("area-view") else STRIDE
    assert largest_area_in_a_view(flashing_points(name, stride), stride) <= VIEW_LIMIT


@pytest.mark.parametrize(
    "name, pixels", [("area-view-under", 147 * 147), ("area-view-over", 148 * 148)]
)
def test_small_patches_have_the_announced_size(name, pixels):
    assert flashing_points(name, 1).sum() == pixels


@pytest.mark.parametrize(
    "name, share", [("area-screen-22", 0.22), ("area-screen-28", 0.28), ("area-30-dim", 0.30)]
)
def test_screen_shares_are_the_announced_ones(name, share):
    assert flashing_points(name, 1).mean() == pytest.approx(share, abs=0.002)


# --- The predictions for IRIS hold on the average of the image ---------------


@pytest.mark.parametrize("name", answers("iris", "fail", sorted(set(BY_LUMINANCE) - {"sustained-3hz"})))
def test_the_average_flashes_too_often_when_iris_should_fail(name):
    assert read(name).average >= TOO_MANY


# area-screen-22 moves the average, but IRIS ignores it: less than 25% of the
# pixels change.
@pytest.mark.parametrize(
    "name", answers("iris", "pass", sorted(set(BY_LUMINANCE) - {"area-screen-22"}))
)
def test_the_average_stays_within_limits_when_iris_should_pass(name):
    assert read(name).average < TOO_MANY


def test_sustained_flashing_keeps_4_to_6_transitions_for_more_than_4_seconds():
    changes = changes_at_the_centre("sustained-3hz")
    assert set(np.diff(changes)) == {11}
    assert changes[-1] - changes[0] > 5 * FPS
    assert read("sustained-3hz").average == 6


# --- Red ---------------------------------------------------------------------


@pytest.mark.parametrize("name", sorted(RED))
def test_red_sequences_do_not_flash_in_luminance(name):
    assert read(name).points.max() == 0


@pytest.mark.parametrize("name, transitions", [("red-under", 6), ("red-over", 7)])
def test_red_sequences_change_the_announced_number_of_times(name, transitions):
    changes = changes_at_the_centre(name)
    assert len(changes) == transitions
    assert changes[-1] - changes[0] < FPS


def test_red_controls_are_above_the_wcag_chromaticity_threshold():
    grey, red = colors_of("red-over")
    assert red_ratio(red) >= 0.8
    assert chromaticity_distance(red, grey) > 0.2


def test_red_small_shift_is_red_only_for_the_older_formula():
    brick, red = colors_of("red-small-shift")
    assert red_ratio(red) >= 0.8
    assert chromaticity_distance(red, brick) < 0.2


# --- Cases where the rules can be read both ways -----------------------------


def test_bars_flash_at_every_point_but_not_on_average():
    assert flashing_points("pan-bars").all()
    assert read("pan-bars").average == 0


def test_scattered_explosions_never_flash_twice_at_the_same_point():
    assert read("explosion-scattered").points.max() <= 2


# --- Needed later to test how a filter lets go -------------------------------


@pytest.mark.parametrize(
    "name", sorted(set(EXPECTED) - {"pan-soft", "pan-scenery", "pan-bars", "sustained-3hz"})
)
def test_sequences_end_on_a_still_image(name):
    assert len(set(read(name).digests[-FPS:])) == 1


def test_filter_toggles_fall_inside_their_sequence():
    for name, entry in EXPECTED.items():
        toggles = entry.get("filter_toggles", [])
        assert toggles == sorted(toggles)
        assert all(0 < t < len(read(name).digests) for t in toggles)
