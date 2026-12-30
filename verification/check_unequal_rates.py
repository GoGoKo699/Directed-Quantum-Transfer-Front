"""Finite constrained optimization at fixed physical deadlines."""

from math import exp, log1p, sqrt


def optimized_bound(links, inverse_rates):
    # Even period count makes the two half endpoints one full site.
    copies, remainder = divmod(links, len(inverse_rates))
    assert not remainder
    deadline = copies * sum(inverse_rates) - 2 * sqrt(links)
    left, right = 0.0, 1.0
    for _ in range(80):
        a = (left + right) / 2
        center = copies * sum(r / (1 + a * r) for r in inverse_rates)
        if center > deadline:
            left = a
        else:
            right = a
    exponent = 2 * (a * deadline - copies * sum(log1p(a * r) for r in inverse_rates))
    return exp(exponent)


n = 10**8
alternating = optimized_bound(n, [1, 3])
uniform = optimized_bound(n, [2])
assert abs(alternating - exp(-4/5)) < 0.0001
assert abs(uniform - exp(-1)) < 0.0001
assert alternating - uniform > 0.08
print(f"Alternating {alternating:.7f}, uniform {uniform:.7f}. OK")
