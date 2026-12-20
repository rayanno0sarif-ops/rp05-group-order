import pytest

from rules import can_create, order_status


LIMIT_CASES = [
    (3, 150, True),
    (2, 100, True),  # TC1
    (2, 99, False),  # TC2
]

SPECIAL_CASES = [
    (150, "ready"),
    (99, "on_hold"),  # TC3
    (100, "ready"),  # TC4
]


@pytest.mark.parametrize("people, total_sar, expected", LIMIT_CASES)
def test_limits(people: int, total_sar: int, expected: bool) -> None:
    result = can_create(people, total_sar)
    assert result is expected


@pytest.mark.parametrize("total_sar, expected", SPECIAL_CASES)
def test_special_rule(total_sar: int, expected: str) -> None:
    result = order_status(total_sar)
    assert result == expected