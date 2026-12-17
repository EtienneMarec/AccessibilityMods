"""Color formulas from WCAG 2.2, for 8-bit sRGB images."""

import numpy as np

# Linear RGB to CIE XYZ, as printed in Understanding SC 2.3.1.
RGB_TO_XYZ = np.array(
    [
        [0.4124564, 0.3575761, 0.1804375],
        [0.2126729, 0.7151522, 0.0721750],
        [0.0193339, 0.1191920, 0.9503041],
    ]
)

_stored = np.arange(256) / 255
LINEAR = np.where(_stored <= 0.04045, _stored / 12.92, ((_stored + 0.055) / 1.055) ** 2.4)
_WEIGHTED = (LINEAR[:, None] * RGB_TO_XYZ[1]).astype(np.float32)


def luminance(frame):
    """Relative luminance (0 to 1) of every pixel of an RGB image."""
    return _WEIGHTED[frame[..., 0], 0] + _WEIGHTED[frame[..., 1], 1] + _WEIGHTED[frame[..., 2], 2]


def grey_for(value):
    """The 8-bit grey whose relative luminance is nearest to `value`."""
    return int(np.abs(LINEAR - value).argmin())


def red_ratio(rgb):
    linear = LINEAR[list(rgb)]
    return float(linear[0] / linear.sum())


def _chromaticity(rgb):
    x, y, z = RGB_TO_XYZ @ LINEAR[list(rgb)]
    scale = x + 15 * y + 3 * z
    return np.array([4 * x / scale, 9 * y / scale])


def chromaticity_distance(rgb_a, rgb_b):
    """Distance in the CIE 1976 UCS diagram. Undefined for pure black."""
    return float(np.linalg.norm(_chromaticity(rgb_a) - _chromaticity(rgb_b)))
