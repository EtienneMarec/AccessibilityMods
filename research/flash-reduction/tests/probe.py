"""Construction checks for the test sequences.

This only verifies that a sequence contains what its description says. It is
not a judge: filters are judged by external tools only (decision 0007).
"""

from collections import deque

import numpy as np

from flashlab.color import luminance

FPS = 60


class TransitionCounter:
    """Counts alternating changes of at least `threshold`, point by point.

    `worst` is the highest number of them in any 60 consecutive frames.
    """

    def __init__(self, shape, threshold=0.1, dark_limit=0.8):
        self.threshold = threshold
        self.dark_limit = dark_limit
        self.direction = np.zeros(shape, np.int8)
        self.low = None
        self.high = None
        self.recent = deque()  # transitions of the last second, one mask per frame
        self.count = np.zeros(shape, np.int16)
        self.worst = np.zeros(shape, np.int16)

    def add(self, values):
        values = np.asarray(values, np.float32)
        if self.low is None:
            self.low, self.high = values.copy(), values.copy()
        self.low = np.minimum(self.low, values)
        self.high = np.maximum(self.high, values)
        up = (
            (self.direction <= 0)
            & (values - self.low >= self.threshold)
            & (self.low < self.dark_limit)
        )
        down = (
            (self.direction >= 0)
            & (self.high - values >= self.threshold)
            & (values < self.dark_limit)
            & ~up
        )
        self.direction = np.where(up, 1, np.where(down, -1, self.direction))
        # Once a direction is taken, only its own extreme matters.
        self.low = np.where(down | (self.direction == 1), values, self.low)
        self.high = np.where(up | (self.direction == -1), values, self.high)
        self.recent.append(up | down)
        self.count = self.count + self.recent[-1]
        if len(self.recent) > FPS:
            self.count = self.count - self.recent.popleft()
        self.worst = np.maximum(self.worst, self.count)


def worst_second_per_point(frames, stride=1):
    counter = None
    for frame in frames:
        values = luminance(frame[::stride, ::stride])
        counter = counter or TransitionCounter(values.shape)
        counter.add(values)
    return counter.worst
