# When the sites have different decay limits

Keep the [directed passive model](result.md) and replace the common amplitude-decay cap by known site caps $`\gamma_j`$ in a fixed interval $`[g,G]`$, with $`0\lt g\le G\lt\infty`$. They may vary arbitrarily from site to site and with chain length. Use half weight at each endpoint in the following sums, denoted by a prime.

```math
A_n=\sum_{j=0}^n{}'\gamma_j^{-1},
\qquad B_n^2=\sum_{j=0}^n{}'\gamma_j^{-2}.
```

At deadline $`T=A_n+x B_n`$, for fixed real $`x`$, the optimal single-excitation transfer probability tends to $`\exp[-\min(x,0)^2]`$. Endpoint conventions differing by bounded times give the same limit. The proof keeps the time for launch and capture.

## A weighted speed limit

Use a rotating frame with real diagonal drift $`-d_j`$. For any $`a\ge0`$ set $`s_j=\sqrt{1+a/\gamma_j}`$, let $`S`$ be the diagonal matrix of the $`s_j`$ and choose diagonal weights $`W_0=1`$, $`W_{j+1}/W_{j}=s_{j}\,s_{j+1}`$. If $`H`$ denotes the original lower bidiagonal drift, then

```math
WHW^{-1}-aI=SHS-a\,\mathrm{diag}(1-d_j/\gamma_j).
```

Passivity makes the right side dissipative. The compensated evolution contracts the Euclidean norm, so

```math
\ln\eta \le 2\left[aT-\sum_j{}'\ln(1+a/\gamma_j)\right].
```

At $`a=\max(0,-x)/B_n`$ the bound is $`-\min(x,0)^2+o(1)`$ by Taylor expansion, since $`na^3=o(1)`$. The construction must attain this bound in the compensated coordinates.

## A pulse on a nonuniform grid

Use the smooth density $`F`$ and width $`w=n^{2/5}`$ of the [uniform proof](result.md). Write $`h=w\ln n`$. Give each interior site a cell of length $`\ell_j=1/(\gamma_j+a)`$. The first physical bond lies at zero and the last at $`L(a)=\sum_{j=1}^{n-1}\ell_j`$. Extend the grid indefinitely in each direction with the corresponding endpoint length. If $`L(0)+2h\le T`$ choose $`a=0`$ and stop after $`T_0=L(0)+2h`$. Otherwise solve $`L(a)+2h=T`$ and put $`T_0=T`$. Monotonicity and a Taylor expansion give

```math
a=\max(0,-x)/B_n+o(n^{-1/2}).
```

For a bond of coordinate $`u`$ set $`f(u)=F((u-z)/w)/w`$ with $`z=t-h`$. Give each unaggregated cell mass $`p_j=\ell_j(f_{\rm left}+f_{\rm right})/2`$ and aggregate the exterior cells into their endpoint as in the uniform construction. The total mass is $`1+O(1/w)`$, by integrating the first derivative over cells of bounded length. Put $`\psi_j=\sqrt{p_j}`$.

At each site define the two rates $`\alpha'_j=f_{\rm right}/(2p_j)`$ and $`\beta'_j=f_{\rm left}/(2p_j)`$, using zero exterior flux at the aggregated ends. Their sum is $`\gamma_j+a`$ in the interior and at most that at the ends. Install the original [matched jump and hopping controls](result.md) with rates $`\alpha_j=\alpha'_j/s_j^2`$ and $`\beta_j=\beta'_j/s_j^2`$. These obey the physical caps. In compensated coordinates the drift is exactly the primed matched drift plus the displayed nonpositive diagonal correction, which vanishes in the interior.

On each unaggregated cell, the trapezoidal error for integrating the spatial derivative of the translated density gives

```math
|\partial_z p_j-(f_{\rm left}-f_{\rm right})|\le C w^{-3}p_j .
```

Indeed cell lengths are uniformly bounded and the third derivative of the density is bounded by a constant times its value divided by $`w^3`$ throughout the cell. Summing telescopes at the aggregated ends. The primed drift acting on $`\psi`$ gives the same flux difference divided by $`2\sqrt{p_j}`$. The norm of the integrated residual is thus at most

```math
C n/w^3 + a\int_0^{T_0}(\sqrt{p_0}+\sqrt{p_n})\,dt
=O(n/w^3+a(h+w))=o(1).
```

The last estimate uses the exponential tails. The pulse starts and ends within vanishing norm of the respective site vectors. By contraction, the compensated receiver amplitude is $`1+o(1)`$. Undoing the compensation gives equality up to $`o(1)`$ in the logarithmic bound at $`T_0`$. Any spare time is spent with controls off.

## Check and scope

Alternate reciprocal caps 1 and 3 on an even number of links. Then $`A_n=2n`$ and $`B_n=\sqrt{5n}`$. Uniform reciprocal cap 2 gives the same arrival time but width $`2\sqrt n`$. At time $`2n-2\sqrt n`$ the probabilities tend to $`e^{-4/5}`$ and $`e^{-1}`$ respectively. Reordering an identical list of interior caps does not affect the limiting front.

The reservoir-engineering setting follows [Metelmann and Clerk](https://arxiv.org/abs/1502.07274). The compensated variable grid is what makes the sharp deadline possible here. The schedules require known caps and independent programmed bonds. A bottleneck whose rate vanishes with length or a bound on control slew is outside this result.

## Reproduce the finite check

From the repository root use Python 3.10 or newer. Run the [standard-library calculation](../verification/check_unequal_rates.py) with `python3 verification/check_unequal_rates.py`. Its final line ends in `OK`. The finite optimizer compares two upper bounds. The programmed pulse supplies the separate attainability argument.

[Learning route](../learning/README.md) · [Project overview](../README.md)
