# The optimal front in a directed passive quantum chain

A stationary one-way path can transport an excitation far but cannot capture it perfectly at the final site. Timed controls allow a different strategy. Arrange destructive interference at every loss port for a moving profile, and translate the profile coherently. An exponential change of coordinates gives both the speed limit and the optimal early-arrival probability.

## Model and result

Place one bosonic mode at each site $`0,\ldots,n`$. The sender supplies the initial mode at site zero. All other modes and Markovian input fields start in vacuum. A predetermined time-dependent quadratic Hamiltonian $`a^\dagger h a`$ and jumps $`L_\mu=\sum_j K_{\mu j}a_j`$ generate the amplitude drift

```math
G=-ih-\tfrac12 K^\dagger K,\qquad G+G^\dagger\preceq0.
```

Require G to be lower bidiagonal throughout. Each site receives input only from its left neighbor. Let $`d_j=-\mathrm{Re}\,G_{jj}\in[0,1]`$. These are **amplitude** decay rates. Allow bounded piecewise continuous controls on any finite run. Local rotating frames remove imaginary diagonal parts without changing transfer magnitude or passivity. There are no extra relay modes, bypass couplings, gains, measurements or feedback.

With $`\partial_t U=GU,\ U(0)=I`$, single-excitation transfer probability is $`\eta=|U_{n0}(T)|^2`$. The no-jump amplitudes evolve by G and any jump leaves the vacuum. More generally the endpoint mode mixes the input with vacuum by a passive linear evolution. After correcting a known phase the channel is pure loss of transmissivity $`\eta`$, since the bath and other input terms are vacuum annihilators of total squared coefficient $`1-\eta`$ by the output commutator.

Let $`\eta_n^*(T)`$ denote the supremum over controls. For any fixed real x,

```math
\boxed{\displaystyle
\lim_{n\to\infty}\eta_n^*(n+x\sqrt n)=
\exp[-\min(x,0)^2].}
```

The corresponding static supremum without a deadline is $`4/e^2`$ by [Directional Quantum Relay Limits](https://github.com/GoGoKo699/Directional-Quantum-Relay-Limits/blob/2740eeb0537537bf7cb9d1504e23e972f8a21393/science/path_ceiling.md). Here every edge can change in time. An amplitude cap $`\Gamma\gt0`$ simply replaces T by $`\Gamma T`$.

## An upper bound for every schedule

Write $`D=\mathrm{diag}(d_j)`$. For $`v\ge1`$ define $`W_{jj}=v^j`$ with all other entries zero. Since each directed hop crosses one link, in the rotating frame

```math
W G W^{-1}=vG+(v-1)D.
```

Hence $`e^{-(v-1)t}W U(t)W^{-1}`$ has drift $`vG-(v-1)(I-D)`$. Its Hermitian part is negative semidefinite and the evolution is contractive. Evaluating the terminal component of a unit input gives

```math
\eta\le\exp\{2[T(v-1)-n\ln v]\}.
```

For $`T\lt n`$ take $`v=n/T`$ and otherwise take one. The early-side exponent $`2[n-T-n\ln(n/T)]`$ tends to $`-x^2`$ in the stated window. A fixed fractional speedup instead incurs exponential suppression in n.

## A pulse and its physical couplings

Take width $`w=n^{2/5}`$ and let F be the probability density proportional to $`\mathrm{sech}^4(u/2)`$ on the real line. It has exponential tails and absolute derivatives of orders one through three bounded by constants times F. Place a translated density on the half-integer bonds of an auxiliary infinite line,

```math
f_{j+1/2}(z)=w^{-1}F((j+1/2-z)/w),\qquad
p_j^\infty=(f_{j-1/2}+f_{j+1/2})/2.
```

Keep the interior site weights unchanged, aggregate all $`j\le0`$ into $`p_0`$, and all $`j\ge n`$ into $`p_n`$. This prescribes endpoint control values without placing any physical sites outside the path. Write $`\psi_j=\sqrt{p_j}`$. Total mass is $`1+O(1/w)`$ uniformly in z by the Riemann-sum error bound using the integral of $`|F'|`$. No z-dependent normalization is needed.

On every physical bond put

```math
\alpha_j=\frac{f_{j+1/2}}{2p_j},\qquad
\beta_{j+1}=\frac{f_{j+1/2}}{2p_{j+1}},
\qquad 0\le j\lt n .
```

Set $`\alpha_n=\beta_0=0`$. Their site sum $`d_j=\alpha_j+\beta_j`$ equals one inside and is at most one at the ends. Choose

```math
G_{jj}=-d_j,\qquad G_{j+1,j}=2\sqrt{\alpha_j\beta_{j+1}}.
```

Use the jump $`\sqrt{2\alpha_j}\,a_j-\sqrt{2\beta_{j+1}}\,a_{j+1}`$ on each link and $`h=i(G-G^\dagger)/2`$. Direct multiplication gives $`K^\dagger K=-(G+G^\dagger)`$. Each jump annihilates the profile because $`2\alpha_jp_j=2\beta_{j+1}p_{j+1}=f_{j+1/2}`$. In particular

```math
(G\psi)_j=\frac{f_{j-1/2}-f_{j+1/2}}{2\sqrt{p_j}},
```

with zero for exterior bonds in this formula.

## Translation error including both ends

On a unit interval the integral of the spatial derivative of the translated density differs from the mean of its two endpoint derivatives by at most a constant times the largest third derivative there, by the trapezoidal rule. Its logarithmic derivative bound compares the density anywhere in the interval with either endpoint. Since the center derivative negates the spatial derivative, on the infinite grid we have

```math
|\partial_z p_j^\infty-(f_{j-1/2}-f_{j+1/2})|
\le Cw^{-3} p_j^\infty .
```

Summing over each exterior half-line telescopes the flux differences. The same relative bound holds for the aggregated endpoints. Dividing by $`2\sqrt{p_j}`$, squaring and summing gives

```math
\|\partial_z\psi-G(z)\psi\|_2\le C' w^{-3}.
```

Averaging the two adjacent bond weights matters. An error of size $`w^{-2}`$ integrated over n links would not vanish at this width.

## Matching the bound on both sides

Allow guard distance $`h_0=w\ln n`$ at both ends. For available time $`T=n+x\sqrt n`$ let

```math
v=\max\{1,(n+2h_0)/T\},\quad
T_0=(n+2h_0)/v,\quad z(t)=-h_0+vt .
```

Use $`G(z(t))`$ through time $`T_0`$, then switch off. The packet starts within vanishing norm of the sender vector and ends within vanishing norm of the receiver vector by the tails and the total mass estimate. Consider the compensated evolution above with this v. Its solution starting at the unit site vector $`e_0`$ is $`y(t)=e^{-(v-1)t}W U(t)e_0`$. The residual of the trial solution $`\psi(z(t))`$ has norm at most

```math
C'v w^{-3}+(v-1)(\sqrt{p_0}+\sqrt{p_n}).
```

The first contribution integrates to $`O(n/w^3)=o(1)`$. For the second, $`p_0`$ is bounded during the entrance guard and decays exponentially in $`z/w`$ for positive z by summing the density tail. The receiver end has the reflected estimate. Their square roots integrate over z to $`O(h_0+w)`$. Since $`v-1=O(n^{-1/2})`$, this cost vanishes too. Contractivity and variation of constants therefore give $`\|y(T_0)-\psi(n+h_0)\|_2=o(1)`$.

Undoing the compensation at the receiver yields

```math
\eta=(1+o(1))\exp\{2[T_0(v-1)-n\ln v]\}.
```

When $`v\gt1`$, $`T_0=T`$ and $`v-1=(2h_0-x\sqrt n)/T`$. The exponent equals $`2(T-n)(v-1)+n(v-1)^2+o(1)`$. Since $`h_0=o(\sqrt n)`$, its limit is $`-x^2`$ on the early side, including zero at x zero. For any fixed positive x, eventually $`v=1`$. This proves the lower bound with launch and capture included.

## Resources and comparison

The protocol requires n independently scheduled dissipative bonds with matched coherent couplings and vacuum baths. Delayed bath response, imperfect synchronization, finite control resolution and background loss have no error allowance in this ideal model. The construction can converge slowly. For finite n and finite T, the sender retains nonzero amplitude by its scalar evolution, so unity is a limiting statement.

[Cirac, Zoller, Kimble and Mabuchi](https://arxiv.org/abs/quant-ph/9611017) developed shaped emission and absorption in a traveling field. [Metelmann and Clerk](https://arxiv.org/abs/1502.07274) describe directionality from coherent and dissipative couplings. [Controlled XX transfer](https://arxiv.org/abs/2005.07819) concerns reciprocal spin dynamics. The proof here uses a strict directed path and a rate cap to compare a moving profile with all time-dependent passive drifts in this class.

The [finite calculation](../verification/check.py) integrates the original drift directly. Its shorter guards, smaller width prefactor and truncated endpoint sums test feasible controls. At 512 links and time 512 it gives about 0.661 transmission, above the static ceiling of about 0.541. This example does not estimate an asymptotic convergence rate.

For an instantaneous ceiling on the interior population, see the [first-arrival law and exact partial launch](capped-front.md).
