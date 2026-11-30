# A completed test script for sensor_analysis.py in the agentic_coding_toolbox repository

import math
import pytest
from sensor_analysis import detect_spikes


def test_detect_spikes_basic():
    data = [10.0, 10.2, 9.8, 10.1, 25.0, 9.9]
    assert detect_spikes(data, threshold=2.0) == [4]


def test_detect_spikes_no_outliers():
    data = [5.0, 5.1, 4.9, 5.0]
    assert detect_spikes(data, threshold=2.0) == []


@pytest.mark.parametrize(
    "degenerate_data",
    [
        [],
        [4.0],
        [4.0, 4.0, 4.0, 4.0],
        [None, float("nan"), float("inf"), float("-inf")],
    ],
    ids=["empty", "single-value", "zero-variance", "all-invalid"],
)
def test_detect_spikes_degenerate_inputs(degenerate_data):
    """Empty, constant, or all-invalid series should return [] without ZeroDivisionError."""
    assert detect_spikes(degenerate_data, threshold=2.0) == []


def test_detect_spikes_preserves_indices_with_invalid_values():
    """Invalid entries before a spike must not shift the returned original index."""
    data = [
        10.0,           # index 0 (valid)
        None,           # index 1 (invalid)
        float("nan"),   # index 2 (invalid)
        10.1,           # index 3 (valid)
        float("inf"),   # index 4 (invalid)
        9.9,            # index 5 (valid)
        10.0,           # index 6 (valid)
        25.0,           # index 7 (valid -> spike, z ≈ 2.24)
        float("-inf"),  # index 8 (invalid)
        10.0,           # index 9 (valid)
    ]
    assert detect_spikes(data, threshold=2.0) == [7]
