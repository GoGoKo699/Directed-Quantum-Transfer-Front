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

## Explore the result

Read the [model and proof](science/result.md) or follow the [30 learning milestones](learning/README.md). Run `python3 verification/check.py` with NumPy and SciPy for the [finite checks](verification/check.py).

[Sources and connections](references/README.md) · [How to check the calculation](verification/README.md)

## Purpose and contact

This repository serves as a record of the work and a guide for the author’s self-directed learning. For discussion or potential collaboration, please contact Ruge Lin at [gogoko699@gmail.com](mailto:gogoko699@gmail.com).
