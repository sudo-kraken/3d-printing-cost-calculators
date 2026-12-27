import math


def number(data, field):
    value = data[field]
    if isinstance(value, bool) or not isinstance(value, (int, float, str)):
        raise ValueError(f"{field} must be a number")
    result = float(value)
    if not math.isfinite(result) or result < 0:
        raise ValueError(f"{field} must be a finite, non-negative number")
    return result


def expected_yield(data):
    size = number(data, "batch_size")
    if size < 1 or not size.is_integer():
        raise ValueError("Batch size must be a positive whole number")
    rate = number(data, "failure_rate")
    if rate >= 100:
        raise ValueError("Failure rate must be less than 100%")
    # Keep fractional losses so small batches include the expected cost of failures.
    return int(size), size * ((100 - rate) / 100)
