"""Serial stages with one visit per finished unit and no yield loss."""


def throughput(capacities, demand):
    if not capacities or any(type(n) is not int or n < 0 for n in [*capacities.values(), demand]):
        raise ValueError("Use complete nonnegative capacities and demand in the same unit and period")
    limit = min(capacities.values())
    return min(limit, demand), sorted(key for key, n in capacities.items() if n == limit)
