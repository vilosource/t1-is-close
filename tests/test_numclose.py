import pytest
import math
from numclose import is_close


def test_close_equal_values():
    """Equal values are always close."""
    assert is_close(1.0, 1.0) is True
    assert is_close(0.0, 0.0) is True
    assert is_close(-5.0, -5.0) is True


def test_close_near_zero_default_rel_tol():
    """Near-zero values fail with default rel_tol but pass with abs_tol."""
    assert is_close(0.0, 1e-12) is False
    assert is_close(0.0, 1e-12, abs_tol=1e-9) is True
    assert is_close(1e-15, -1e-15) is False
    assert is_close(1e-15, -1e-15, abs_tol=1e-12) is True


def test_close_large_magnitude():
    """Large-magnitude values pass with default rel_tol."""
    assert is_close(1e100, 1e100 + 1e90) is True
    assert is_close(1e100, 1e100 * (1 + 1e-10)) is True
    assert is_close(1e100, 1e100 * 1.000000001) is False


def test_close_tolerance_interaction():
    """Test interaction between rel_tol and abs_tol."""
    abs_tol = 0.5
    assert is_close(0.1, 0.5, rel_tol=1e-9, abs_tol=abs_tol) is True
    assert is_close(0.1, 0.6, rel_tol=1e-9, abs_tol=abs_tol) is True


def test_close_negative_tolerance_raises():
    """Negative tolerances raise ValueError."""
    with pytest.raises(ValueError):
        is_close(1.0, 1.0, rel_tol=-1e-9)
    with pytest.raises(ValueError):
        is_close(1.0, 1.0, abs_tol=-1e-9)


def test_close_nan():
    """NaN propagation: is_close(nan, x) returns False for any x."""
    nan = float("nan")
    assert is_close(nan, nan) is False
    assert is_close(nan, 1.0) is False
    assert is_close(1.0, nan) is False
    assert is_close(nan, 0.0) is False
    assert is_close(nan, float("inf")) is False


def test_close_infinity():
    """Infinity behavior."""
    inf = float("inf")
    assert is_close(inf, inf) is True
    assert is_close(inf, -inf) is False
    assert is_close(-inf, -inf) is True
    assert is_close(inf, 1e308) is False
    assert is_close(-inf, -1e308) is False


def test_close_simple_cases():
    """Simple non-edge cases."""
    assert is_close(1.0, 1.0000000001) is True
    assert is_close(1.0, 1.000001) is False
    assert is_close(1.0000000001, 1.0) is True