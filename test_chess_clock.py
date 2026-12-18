"""Tests for the chess time-control calculator."""

import pytest

from chess_clock import compute_time_control


def test_standard_time_control():
    result = compute_time_control(90, 30, 40)
    assert result["total_clock_seconds"] == 90 * 60 + 30 * 40
    assert result["total_clock_minutes"] == result["total_clock_seconds"] / 60
    assert result["average_seconds_per_move"] == result["total_clock_seconds"] / 40
    assert result["moves"] == 40


def test_zero_increment():
    result = compute_time_control(60, 0, 30)
    assert result["total_clock_seconds"] == 3600
    assert result["average_seconds_per_move"] == 120


def test_zero_total_time():
    result = compute_time_control(0, 10, 20)
    assert result["total_clock_seconds"] == 200
    assert result["average_seconds_per_move"] == 10


def test_fractional_minutes():
    result = compute_time_control(15.5, 5, 40)
    assert result["total_clock_seconds"] == 15.5 * 60 + 5 * 40


def test_bullet_time_control():
    result = compute_time_control(3, 2, 60)
    assert result["total_clock_seconds"] == 3 * 60 + 2 * 60


def test_zero_moves_rejected():
    with pytest.raises(ValueError):
        compute_time_control(60, 10, 0)


def test_negative_moves_rejected():
    with pytest.raises(ValueError):
        compute_time_control(60, 10, -5)


def test_negative_total_rejected():
    with pytest.raises(ValueError):
        compute_time_control(-10, 10, 20)


def test_negative_increment_rejected():
    with pytest.raises(ValueError):
        compute_time_control(60, -5, 20)


def test_boolean_moves_rejected():
    with pytest.raises(ValueError):
        compute_time_control(60, 10, True)
