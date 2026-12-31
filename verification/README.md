# Reproduction

## [The optimal front in a directed passive quantum chain](../science/result.md)

Run `python3 verification/check.py` from the repository root with Python 3.11 and numpy, scipy. Successful execution ends without an assertion failure. The finite examples exercise the calculation under the assumptions on the linked page. The general conclusion uses the proof there.

## [Partial launch](../science/capped-front.md)

Run `python3 verification/check_partial_launch.py` with the same dependencies.
The drift on three sites has diagonal −1 and both directed links equal to √2.
The symmetric part is negative semidefinite. The shift cubed vanishes, so
the original receiver amplitude at time t is t² exp(−t).

The program integrates the modified drift at caps 0, 0.1, 0.5 and 1. It checks
all three amplitudes against the closed form at 201 times through time 2,
with absolute tolerance 10⁻¹⁰. At cap 0.5 the receiver amplitude at time 1
is about 0.260130048. This checks the finite control identity. The limiting
optimality argument also requires the propagation bound.
