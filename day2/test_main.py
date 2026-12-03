import pytest

from main import find_distance, find_longest_travel

@pytest.mark.parametrize("program, expected", [
    ("roygbv", 11),
    ("vbgyor", 30),
    ])
def test_find_distance(program, expected):
    assert find_distance(program) == expected

@pytest.mark.parametrize("program, expected", [
    ("rybryb", "rrbbyy"),
    ("vrvbvg", "rvvvbg"),
    ])
def test_find_furthest(program, expected):
    assert find_longest_travel(program) == expected
