import pytest
from duration import format_duration


def test_duration_zero():
    assert format_duration(0) == "0 seconds"


def test_duration_seconds_branch():
    # Lower bound (1)
    assert format_duration(1) == "1 seconds"
    # Upper bound (59)
    assert format_duration(59) == "59 seconds"
    # Middle value
    assert format_duration(30) == "30 seconds"


def test_duration_minutes_branch():
    # Boundary: 60 should be 1 minutes, not 60 seconds
    assert format_duration(60) == "1 minutes"
    # One less than 60 is still seconds
    assert format_duration(59) == "59 seconds"
    # Upper bound (3599 -> 59 minutes)
    assert format_duration(3599) == "59 minutes"
    # Middle value
    assert format_duration(1800) == "30 minutes"


def test_duration_hours_branch():
    # Boundary: 3600 should be 1 hours
    assert format_duration(3600) == "1 hours"
    # One less than 3600 is still minutes
    assert format_duration(3599) == "59 minutes"
    # Upper bound (86399 -> 23 hours)
    assert format_duration(86399) == "23 hours"
    # Middle value
    assert format_duration(43200) == "12 hours"


def test_duration_days_branch():
    # Boundary: 86400 should be 1 days
    assert format_duration(86400) == "1 days"
    # One less than 86400 is still hours
    assert format_duration(86399) == "23 hours"
    # Multiple days
    assert format_duration(172800) == "2 days"
    # Many days
    assert format_duration(864000) == "10 days"


def test_duration_negative_input():
    with pytest.raises(ValueError):
        format_duration(-1)


def test_duration_non_integer_input():
    with pytest.raises(ValueError):
        format_duration(1.5)
    with pytest.raises(ValueError):
        format_duration("60")