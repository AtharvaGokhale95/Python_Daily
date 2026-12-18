"""Tests for every Descriptive Stats solution and revisit. Run: pytest 03-math-and-strings/descriptive-stats-from-scratch -v

What is covered (floats are compared with pytest.approx, never with ==):
  mean, median, mode, std, percentile   hand-checked cases for each function
  every function                         returns a float where the rules say so, never changes
                                         the list, rejects bad data (TypeError / ValueError)
  std                                    sample (n - 1) is the default; one value + sample -> ValueError
  percentile                             q outside 0-100 -> ValueError; q not an int -> TypeError
  cross-check                            1,000 random lists against numpy (numpy is used only here)
"""
import random

import pytest

from helpers import approaches

MEAN = approaches(__file__, "mean")
MEDIAN = approaches(__file__, "median")
MODE = approaches(__file__, "mode")
STD = approaches(__file__, "std")
PERCENTILE = approaches(__file__, "percentile")


def _each(**groups):
    """Every approach of several functions, with test ids like 'median-solution_1_from_scratch'."""
    return [pytest.param(solve, id=f"{name}-{solve.name}") for name, group in groups.items() for solve in group]


# ---------------------------------------------------------------- hand-checked cases

MEAN_CASES = [  # (data, expected)
    pytest.param([1, 2, 3, 4], 2.5, id="basic"),
    pytest.param([5], 5.0, id="single-value"),
    pytest.param([-1, -2, -3], -2.0, id="negatives"),
    pytest.param([0.1, 0.2, 0.3], 0.2, id="floats"),
    pytest.param([1, 2.5], 1.75, id="int-and-float"),
]

MEDIAN_CASES = [  # (data, expected)
    pytest.param([1, 2, 3], 2.0, id="odd-count"),
    pytest.param([1, 2, 3, 4], 2.5, id="even-count"),
    pytest.param([3, 1, 2], 2.0, id="unsorted-odd"),
    pytest.param([4, 1, 3, 2], 2.5, id="unsorted-even"),
    pytest.param([7], 7.0, id="single-value"),
    pytest.param([1, 2], 1.5, id="two-values"),
    pytest.param([1, 2, 2, 2, 3], 2.0, id="duplicates"),
    pytest.param([-5, -1, -3], -3.0, id="negatives"),
]

MODE_CASES = [  # (data, expected)
    pytest.param([1, 2, 2, 3], 2, id="one-winner"),
    pytest.param([1, 1, 2, 2, 3], 1, id="tie-smallest-comes-first"),
    pytest.param([3, 3, 1, 1], 1, id="tie-smallest-comes-last"),
    pytest.param([5, 4, 3], 3, id="all-distinct"),
    pytest.param([7], 7, id="single-value"),
    pytest.param([-1, -1, 2], -1, id="negatives"),
    pytest.param([2.5, 1.5, 2.5], 2.5, id="floats"),
]

STD_CASES = [  # (data, sample, expected)
    pytest.param([2, 4, 4, 4, 5, 5, 7, 9], False, 2.0, id="population"),
    pytest.param([2, 4, 4, 4, 5, 5, 7, 9], True, 2.138089935299395, id="sample"),
    pytest.param([1, 2], False, 0.5, id="two-values-population"),
    pytest.param([1, 2], True, 0.7071067811865476, id="two-values-sample"),
    pytest.param([5, 5, 5], False, 0.0, id="constant-population"),
    pytest.param([5, 5, 5], True, 0.0, id="constant-sample"),
    pytest.param([5], False, 0.0, id="one-value-population"),
]

PERCENTILE_CASES = [  # (data, q, expected)
    pytest.param([1, 2, 3, 4, 5], 0, 1.0, id="q0-is-the-min"),
    pytest.param([1, 2, 3, 4, 5], 100, 5.0, id="q100-is-the-max"),
    pytest.param([1, 2, 3, 4, 5], 50, 3.0, id="q50-is-the-median-odd"),
    pytest.param([1, 2, 3, 4], 50, 2.5, id="q50-is-the-median-even"),
    pytest.param([1, 2, 3, 4, 5], 25, 2.0, id="q25-on-a-value"),
    pytest.param([1, 2, 3, 4], 25, 1.75, id="q25-between-values"),
    pytest.param([10, 20, 30, 40, 50], 90, 46.0, id="q90-between-values"),
    pytest.param([5, 1, 4, 2, 3], 25, 2.0, id="unsorted-same-as-sorted"),
    pytest.param([7], 30, 7.0, id="single-value"),
]


@pytest.mark.parametrize("solve", MEAN, ids=repr)
@pytest.mark.parametrize("data, expected", MEAN_CASES)
def test_mean(solve, data, expected):
    assert solve(data) == pytest.approx(expected)


@pytest.mark.parametrize("solve", MEDIAN, ids=repr)
@pytest.mark.parametrize("data, expected", MEDIAN_CASES)
def test_median(solve, data, expected):
    assert solve(data) == pytest.approx(expected)


@pytest.mark.parametrize("solve", MODE, ids=repr)
@pytest.mark.parametrize("data, expected", MODE_CASES)
def test_mode(solve, data, expected):
    assert solve(data) == expected


@pytest.mark.parametrize("solve", STD, ids=repr)
@pytest.mark.parametrize("data, sample, expected", STD_CASES)
def test_std(solve, data, sample, expected):
    assert solve(data, sample=sample) == pytest.approx(expected)


@pytest.mark.parametrize("solve", STD, ids=repr)
def test_std_default_is_sample(solve):
    assert solve([2, 4, 4, 4, 5, 5, 7, 9]) == pytest.approx(2.138089935299395)


@pytest.mark.parametrize("solve", STD, ids=repr)
def test_std_sample_needs_two_values(solve):
    with pytest.raises(ValueError):
        solve([5], sample=True)
    with pytest.raises(ValueError):
        solve([5])  # sample=True is the default


@pytest.mark.parametrize("solve", PERCENTILE, ids=repr)
@pytest.mark.parametrize("data, q, expected", PERCENTILE_CASES)
def test_percentile(solve, data, q, expected):
    assert solve(data, q) == pytest.approx(expected)


# ---------------------------------------------------------------- rules for every function

@pytest.mark.parametrize("solve", _each(mean=MEAN, median=MEDIAN, std=STD))
def test_returns_a_float(solve):
    assert type(solve([1, 2, 3])) is float  # even for a list of ints


@pytest.mark.parametrize("solve", PERCENTILE, ids=repr)
def test_percentile_returns_a_float(solve):
    assert type(solve([1, 2, 3], 50)) is float


@pytest.mark.parametrize("solve", _each(mean=MEAN, median=MEDIAN, mode=MODE, std=STD))
def test_list_not_changed(solve):
    data = [3, 1, 2, 2]
    solve(data)
    assert data == [3, 1, 2, 2]


@pytest.mark.parametrize("solve", PERCENTILE, ids=repr)
def test_percentile_list_not_changed(solve):
    data = [3, 1, 2, 2]
    solve(data, 50)
    assert data == [3, 1, 2, 2]


# ---------------------------------------------------------------- bad inputs

BAD_DATA = [  # (data, expected exception): checked for every function
    pytest.param([], ValueError, id="empty-list"),
    pytest.param(None, TypeError, id="none"),
    pytest.param((1, 2, 3), TypeError, id="tuple"),
    pytest.param([1, "2", 3], TypeError, id="string-in-list"),
]

BAD_Q = [  # (q, expected exception)
    pytest.param(-1, ValueError, id="below-0"),
    pytest.param(101, ValueError, id="above-100"),
    pytest.param(50.5, TypeError, id="float"),
    pytest.param("50", TypeError, id="string"),
]


@pytest.mark.parametrize("solve", _each(mean=MEAN, median=MEDIAN, mode=MODE, std=STD))
@pytest.mark.parametrize("data, exc", BAD_DATA)
def test_bad_data(solve, data, exc):
    with pytest.raises(exc):
        solve(data)


@pytest.mark.parametrize("solve", PERCENTILE, ids=repr)
@pytest.mark.parametrize("data, exc", BAD_DATA)
def test_percentile_bad_data(solve, data, exc):
    with pytest.raises(exc):
        solve(data, 50)


@pytest.mark.parametrize("solve", PERCENTILE, ids=repr)
@pytest.mark.parametrize("q, exc", BAD_Q)
def test_percentile_bad_q(solve, q, exc):
    with pytest.raises(exc):
        solve([1, 2, 3], q)


# ---------------------------------------------------------------- cross-check against numpy

def _random_lists(count=1_000, seed=1):
    """count random lists of 2-50 numbers: half ints (-100..100, so repeats happen), half floats."""
    rng = random.Random(seed)
    for _ in range(count):
        n = rng.randint(2, 50)
        if rng.random() < 0.5:
            yield [rng.randint(-100, 100) for _ in range(n)]
        else:
            yield [rng.uniform(-1000, 1000) for _ in range(n)]


@pytest.mark.parametrize("solve", MEAN, ids=repr)
def test_mean_against_numpy(solve):
    np = pytest.importorskip("numpy")  # skips only this test if numpy is not installed
    for data in _random_lists():
        assert solve(data) == pytest.approx(np.mean(data), abs=1e-9), data


@pytest.mark.parametrize("solve", MEDIAN, ids=repr)
def test_median_against_numpy(solve):
    np = pytest.importorskip("numpy")
    for data in _random_lists():
        assert solve(data) == pytest.approx(np.median(data), abs=1e-9), data


@pytest.mark.parametrize("solve", STD, ids=repr)
def test_std_against_numpy(solve):
    np = pytest.importorskip("numpy")
    for data in _random_lists():
        assert solve(data, sample=True) == pytest.approx(np.std(data, ddof=1), abs=1e-9), data
        assert solve(data, sample=False) == pytest.approx(np.std(data, ddof=0), abs=1e-9), data


@pytest.mark.parametrize("solve", PERCENTILE, ids=repr)
def test_percentile_against_numpy(solve):
    np = pytest.importorskip("numpy")
    for data in _random_lists(count=200):  # 200 lists x 101 values of q = 20,200 checks
        expected = np.percentile(data, range(101))  # every q from 0 to 100 at once
        for q in range(101):
            assert solve(data, q) == pytest.approx(expected[q], abs=1e-9), (data, q)
