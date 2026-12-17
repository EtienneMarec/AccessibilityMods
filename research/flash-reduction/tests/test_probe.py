import numpy as np

from tests.probe import TransitionCounter


def worst(values):
    counter = TransitionCounter(())
    for value in values:
        counter.add(value)
    return int(counter.worst)


def test_counts_each_change_of_direction():
    assert worst([0, 0.5, 0, 0.5]) == 3


def test_a_rise_in_small_steps_is_one_transition():
    assert worst(np.linspace(0, 1, 50)) == 1


def test_ignores_changes_below_the_threshold():
    assert worst([0.2, 0.29] * 10) == 0


def test_ignores_flashes_whose_darker_image_is_bright():
    assert worst([0.82, 0.95] * 10) == 0


def test_only_looks_at_one_second_at_a_time():
    still = [0.0] * 60
    assert worst([0, 0.5, 0] + still + [0.5, 0, 0.5]) == 3
