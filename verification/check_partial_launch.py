"""Integrate a three-mode partial launch and compare with the exact trajectory."""
from math import exp, sqrt

import numpy as np
from scipy.integrate import solve_ivp


def check(p):
    g = np.diag([-1.0] * 3) + np.diag([sqrt(2.0)] * 2, -1)
    assert np.linalg.eigvalsh(g + g.T).max() < 1e-13

    def rhs(t, z):
        u = exp(-t)
        scale = sqrt(p) * u / sqrt(1 - p + p * u**2)
        d = np.diag([scale, 1.0, 1.0])
        return (d @ g @ d) @ z

    times = np.linspace(0, 2, 201)
    sol = solve_ivp(rhs, [0, 2], [1, 0, 0], t_eval=times, rtol=1e-12, atol=1e-14)
    assert sol.success
    # exp(Gt) e_0 follows from the nilpotent shift of order three.
    u = np.exp(-times)
    expected = np.array([np.sqrt(1 - p + p*u**2),
                         sqrt(2*p)*times*u,
                         sqrt(p)*times**2*u])
    error = np.abs(expected - sol.y).max()
    assert error < 1e-10
    assert (sol.y[1]**2).max() <= p + 1e-12
    print(f"cap={p:g}, receiver amplitude at t=1 {sol.y[2, 100]:.9f}, error {error:.2g}")


if __name__ == "__main__":
    for cap in (0, 0.1, 0.5, 1):
        check(cap)
