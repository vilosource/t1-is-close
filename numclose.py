import math


def is_close(a: float, b: float, rel_tol: float = 1e-9, abs_tol: float = 0.0) -> bool:
    """Check if two floats are close, matching math.isclose semantics."""
    if rel_tol < 0 or abs_tol < 0:
        raise ValueError("tolerances must be non-negative")

    if math.isnan(a) or math.isnan(b):
        return False

    if a == b:
        return True

    if math.isinf(a) or math.isinf(b):
        return False

    diff = abs(a - b)
    max_abs = max(abs(a), abs(b))
    return diff <= max(rel_tol * max_abs, abs_tol)