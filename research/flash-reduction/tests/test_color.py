import numpy as np
import pytest

from flashlab.color import chromaticity_distance, grey_for, luminance, red_ratio


def color(*rgb):
    return np.array([[rgb]], np.uint8)


def test_luminance_follows_the_wcag_weights():
    assert luminance(color(0, 0, 0))[0, 0] == 0
    assert luminance(color(255, 255, 255))[0, 0] == pytest.approx(1, abs=1e-6)
    assert luminance(color(255, 0, 0))[0, 0] == pytest.approx(0.2126729, abs=1e-6)


def test_luminance_is_not_proportional_to_the_stored_value():
    # A half-way grey on screen emits about a fifth of the light of white.
    assert luminance(color(127, 127, 127))[0, 0] == pytest.approx(0.2122, abs=1e-4)


def test_grey_for_picks_the_nearest_grey():
    assert grey_for(0) == 0
    assert grey_for(1) == 255
    assert grey_for(0.2122) == 127


def test_red_ratio_uses_linear_values():
    assert red_ratio((255, 0, 0)) == pytest.approx(1)
    assert red_ratio((127, 127, 127)) == pytest.approx(1 / 3)


def test_chromaticity_distance_between_red_and_grey():
    # sRGB red is at u'=0.4507 v'=0.5229 and D65 white at u'=0.1978 v'=0.4683.
    assert chromaticity_distance((255, 0, 0), (127, 127, 127)) == pytest.approx(0.2587, abs=5e-4)
