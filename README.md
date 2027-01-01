# How fast can a passive one-way chain transfer a quantum state?

**One amplitude damping time per link suffices for asymptotically perfect transfer.** The best static chain retains at most $`4/e^2\approx0.541`$ of a single excitation. Timed couplings let the receiver collect nearly all of it.

With n directed nearest-neighbor links and local amplitude decay rates at most one, the optimal transfer probability at time $`n+x\sqrt n`$ tends to

```math
\exp[-\min(x,0)^2].
```

| Deadline | Limiting transfer probability |
| --- | ---: |
| Two square-root widths early | 0.0183 |
| One width early | 0.3679 |
| On time or later | 1 |

The sender and receiver are internal oscillator modes. Each neighboring pair shares a programmed vacuum loss port. The profile travels by coherent hopping while the two local contributions to each port cancel. A change of coordinates quantifies the loss when the profile must move faster. The time budget includes the launch and the capture.

## How slow may an individual site become?

The Gaussian transfer front persists for arbitrary calibrated positive rate caps when no single reciprocal rate contributes a macroscopic fraction of the quadratic width.

[Read the argument](science/slow-sites.md) · [Check the example](verification/check_slow_sites.py)

Run `python3 verification/check_slow_sites.py` from the repository root.

## When the sites have different decay limits

For calibrated local rate caps bounded away from zero and infinity, the average reciprocal rate sets the propagation time per link. The root mean square of those reciprocals sets the width of the arrival front. Fixing the average leaves room to vary the width. [Proof and example](science/unequal-rates.md)

## If the channel can hold only half an excitation

At a deadline where the uncapped chain can deliver half the excitation, a
half-population cap reduces the limiting optimum to **one quarter**.
More generally, the cap multiplies the whole first arrival profile.

[Quantum-Transfer-Staircase](https://github.com/GoGoKo699/Quantum-Transfer-Staircase)
supplies the idea of separating the sender from the population in transit at
an intermediate time. Here the weighted propagation bound controls how much
of that population can arrive. A partial launch keeps the reserve on the same sender.

[First-arrival theorem and construction](science/capped-front.md)

## Explore the result

Read the [model and proof](science/result.md) or follow the [30 learning milestones](learning/README.md). Run `python3 verification/check.py` with NumPy and SciPy for the [finite checks](verification/check.py).

[Sources and connections](references/README.md) · [How to check the calculation](verification/README.md)

## Purpose and contact

This repository serves as a record of the work and a guide for the author’s self-directed learning. For discussion or potential collaboration, please contact Ruge Lin at [gogoko699@gmail.com](mailto:gogoko699@gmail.com).
