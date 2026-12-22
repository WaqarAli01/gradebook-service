# tests/test_result.py
from result import letter, passed, add_bonus


def test_letters() -> None:
    assert letter(90) == "A"
    assert letter(70) == "B"
    assert letter(55) == "C"
    assert letter(10) == "F"


def test_letter_boundaries() -> None:
    assert letter(80) == "A"
    assert letter(65) == "B"
    assert letter(50) == "C"


def test_passed() -> None:
    assert passed(50) is True
    assert passed(49.9) is False

def test_add_bonus() -> None:
    assert add_bonus(80.0, 10.0) == 90.0
    assert add_bonus(95.0, 20.0) == 100.0