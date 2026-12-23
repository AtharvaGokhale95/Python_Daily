"""Tests for every Word Frequency Counter solution and every revisit.

Run: pytest 04-dictionaries-hash-maps/word-frequency-counter -v
Only the revisits:  pytest 04-dictionaries-hash-maps/word-frequency-counter -k revisit -v

`approaches(__file__, "wordFrequency")` loads the `wordFrequency` method of every
solution_*.py and the `wordFrequency` / `wordFrequency_<style>` methods of every
revisits/revisit_*.py (revisit 1, 2, 3 ... all picked up automatically). A method
that still raises NotImplementedError is skipped, so an unfinished revisit starter
does not fail the run.
"""
import pytest

from helpers import approaches

APPROACHES = approaches(__file__, "wordFrequency")

CASES = [
    # Basic counting
    pytest.param("the cat and the hat. The END!", [("the", 3), ("and", 1), ("cat", 1), ("end", 1), ("hat", 1)], id="example"),
    pytest.param("hello", [("hello", 1)], id="one-word"),
    pytest.param("go go go", [("go", 3)], id="same-word"),
    pytest.param("", [], id="empty"),
    pytest.param("  ,.!? \n\t ", [], id="only-punctuation"),
    # Ordering
    pytest.param("b b a a a c", [("a", 3), ("b", 2), ("c", 1)], id="by-count"),
    pytest.param("b a c", [("a", 1), ("b", 1), ("c", 1)], id="ties-alphabetical"),
    pytest.param("zebra apple zebra apple mango", [("apple", 2), ("zebra", 2), ("mango", 1)], id="tie-not-first-appearance"),
    # Splitting rules
    pytest.param("Hat hat HAT", [("hat", 3)], id="case-insensitive"),
    pytest.param("end.Start", [("end", 1), ("start", 1)], id="dot-separates"),
    pytest.param("a,b;c", [("a", 1), ("b", 1), ("c", 1)], id="commas-semicolons"),
    pytest.param("x\ny\r\nx", [("x", 2), ("y", 1)], id="newlines"),
    pytest.param("don't don't do", [("don't", 2), ("do", 1)], id="apostrophe-inside"),
    pytest.param("'quoted' quoted", [("quoted", 2)], id="apostrophes-at-ends"),
    pytest.param("' '' it's", [("it's", 1)], id="lone-apostrophes-dropped"),
    pytest.param("route 66 route", [("route", 2), ("66", 1)], id="digits"),
    pytest.param("café", [("caf", 1)], id="non-ascii-letter-splits"),
]


@pytest.mark.parametrize("solve", APPROACHES, ids=repr)
@pytest.mark.parametrize("text, expected", CASES)
def test_cases(solve, text, expected):
    assert solve(text) == expected


@pytest.mark.parametrize("solve", APPROACHES, ids=repr)
def test_returns_list_of_tuples(solve):
    out = solve("a b a")
    assert isinstance(out, list) and all(type(x) is tuple for x in out)


@pytest.mark.parametrize("solve", APPROACHES, ids=repr)
@pytest.mark.parametrize("bad", [None, 42, ["a", "b"], b"bytes"], ids=["none", "int", "list", "bytes"])
def test_bad_input(solve, bad):
    with pytest.raises(TypeError):
        solve(bad)


@pytest.mark.parametrize("solve", APPROACHES, ids=repr)
def test_large(solve):
    words = [f"w{i:03d}" for i in range(1000)]
    text = " ".join(words * 100) + " w999"
    out = solve(text)
    assert len(out) == 1000
    assert out[0] == ("w999", 101)
    assert out[1] == ("w000", 100)
