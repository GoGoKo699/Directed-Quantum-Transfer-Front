# Where does a lost excitation go?

[Project](../README.md) · [Argument](../science/result.md) · [Examples](../verification/README.md)

## Reading bridge

Start with M. B. Plenio and P. L. Knight, [*The quantum jump approach to dissipative dynamics in quantum optics*](https://arxiv.org/pdf/quant-ph/9702007v1), §IV A and C.

Between jumps the single-excitation amplitude evolves by a contraction. A jump removes the only excitation, so the squared final amplitude already includes the survival probability. Weighting sites by distance reveals how fast this amplitude can travel.

For a chain with a population cap, focus on [§IV.A, equations (66)–(67)](https://arxiv.org/pdf/quant-ph/9702007v1#page=27).
The sender can keep a reserve even when some of the traveling pulse is lost.
Trace the unnormalized downstream amplitudes through the [partial launch](../science/capped-front.md).
A population fraction of one half calls for an amplitude factor of one over the square root of two.

The first 6 steps establish the objects needed to ask **where does a lost excitation go?** The remaining 24 develop the argument for **how can a timed chain saturate the propagation bound?** Each step uses the preceding conclusions. The last step tests where the result applies.

## Foundations

Use the reading above and the [problem statement](../README.md).

**M01** · Distinguish amplitude decay from occupation decay.

**M02** · Write the vacuum single-excitation evolution.

**M03** · Connect a transfer matrix element to pure-loss transmissivity.

**M04** · Remove on-site detunings by a rotating frame.

**M05** · Use the dissipative part of the drift to bound propagator norm and the total interior occupation.

**M06** · Compare the static path ceiling with the timed problem.

## How can a timed chain saturate the propagation bound?

Follow the [construction and proof](../science/result.md), then compare the [finite check](../verification/check.py).

**M07** · Conjugate a directed hop by a diagonal exponential.

**M08** · Identify why the strict nearest-neighbor condition matters.

**M09** · Subtract the scalar growth term to recover contractivity.

**M10** · Optimize the resulting early-deadline bound.

**M11** · Expand the bound in the square-root arrival window.

**M12** · Choose a smooth translated density with exponential tails.

**M13** · Bound the discretized total mass uniformly in pulse position.

**M14** · Aggregate the exterior tails into physical endpoint weights.

**M15** · Divide each bond weight between its neighboring sites.

**M16** · Verify the instantaneous amplitude damping budget.

**M17** · Build the local jump matrix and Hermitian hopping matrix.

**M18** · Check cancellation of the two amplitudes at a loss port.

**M19** · Compute the discrete flux acting on the profile.

**M20** · Apply the trapezoidal rule to its spatial derivative.

**M21** · Sum the flux residual through each exterior tail.

**M22** · Bound the norm of the translation error.

**M23** · Choose a width that controls accumulated error and launch overhead.

**M24** · Select the travel speed at a prescribed deadline.

**M25** · Determine where the compensated drift differs from the rescaled drift.

**M26** · Integrate the two endpoint defects through the complete sweep.

**M27** · Use variation of constants to bound the terminal mismatch.

**M28** · Undo the exponential weighting and square the receiver amplitude.

**M29** · Check a finite physical trajectory and the [partial launch](../verification/check_partial_launch.py) without exponential weights.

**M30** · Distinguish limiting unity from finite-time transfer. Explain why the [first-arrival limit under a cap](../science/capped-front.md) can be strictly smaller than either separate ceiling.

[Return to the result](../README.md)

## When the sites have different decay limits

Keep the sum of the reciprocal caps fixed. Why does redistributing them change the launch time needed for a given early success probability? Compare the linear and quadratic terms after conjugating the drift.

[Work through the argument](../science/unequal-rates.md) · [Check a finite case](../verification/check_unequal_rates.py)
