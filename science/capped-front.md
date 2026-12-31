# When only part of the excitation can travel

The interior of a one-way chain may have a strict population budget even when
its sender can hold a full excitation. At an early deadline, two effects combine.
Only the amount already moving can reach the receiver, and propagation still
attenuates that amount.

## First arrival

Use the [passive model](result.md) on sites $`0,\ldots,n`$. Start with one
excitation at site zero and vacuum elsewhere. The prescribed drift $`G(t)`$
is lower bidiagonal, with $`G+G^\dagger\preceq0`$ and amplitude decay rates
between zero and one. No gain, additional storage, feedback or bypass is
available. For $`\dot u=Gu`$ the population at site $`j`$ is $`|u_j|^2`$.
Every jump leaves vacuum, so the amplitudes remain unnormalized.

For fixed $`0\le p\le1`$ require at every instant

```math
\sum_{j=1}^{n-1}|u_j(t)|^2\le p.
```

Let $`\eta_{n,p}^*(T)`$ be the supremum of the final receiver population.
For every fixed real $`x`$,

```math
\lim_{n\to\infty}\eta_{n,p}^*(n+x\sqrt n)
=p\,e^{-\min(x,0)^2}.
```

For example, take $`p=1/2`$ and $`x=-\sqrt{\ln 2}`$. The unconstrained
front is one half. The optimum under the cap is **one quarter**. Applying
the two ceilings separately would allow one half.

## Which amplitude can still arrive?

Adapt the [intermediate-time decomposition](https://github.com/GoGoKo699/Quantum-Transfer-Staircase/blob/8e3d388209df3978472c22fbb03cb739bad04853/science/cone.md)
of Quantum-Transfer-Staircase. There, repeated intervals count the crossings of a
reciprocal chain. Here a single cut must retain the full arrival profile.

The [weighted contraction](result.md) on an interval of duration $`s`$ bounds the
norm reaching sites at least $`d`$ links beyond the right edge of a vector's
initial support. For a unit vector this bound is

```math
B(d,s)=\inf_{v\ge1} e^{(v-1)s}v^{-d}.
```

Indeed, if the initial support ends at $`j`$, the weighted input norm is at most
$`v^j`$, and the final tail carries weight at least $`v^{j+d}`$. This is a bound
on the entire tail, with no factor for the number of sites. For $`0\lt s\lt d`$,

```math
\ln B=d-s-d\ln(d/s)\le -\frac{(d-s)^2}{2d}.
```

For $`s\ge d`$ the bound is one. Set $`T=n+x\sqrt n`$ and choose

```math
t=n^{2/3},\qquad m=\left\lceil t+n^{5/12}\right\rceil.
```

For sufficiently large $`n`$ we have $`0\lt t\lt T`$ and $`m\lt n`$. At time
$`t`$, split the vector into the sender, sites 1 through $`m`$, and all sites
farther right including the receiver. Propagate these three pieces with the
same controls. The triangle inequality gives

```math
|u_n(T)|\le B(n,T-t)+\sqrt p\,B(n-m,T-t)+B(m+1,t).
```

The sender has too little time left. The last term bounds the small norm
already ahead of the moving cut, which cannot grow under subsequent passive
evolution. Both terms vanish since their distance surpluses dominate the
square roots of the respective distances. The middle vector has squared norm
at most $`p`$. Its deadline relative to distance satisfies

```math
\frac{T-t-(n-m)}{\sqrt{n-m}}\longrightarrow x.
```

Expanding the logarithm, or using the bound one on the late side, gives a
middle factor $`B\to e^{-\min(x,0)^2/2}`$. Squaring the amplitude bound proves
the upper limit, including arbitrary interference between the pieces.

## A partial launch from the original sender

Start with any unconstrained schedule in a frame with real diagonal. Write
$`u_0(t)=\exp(-\int_0^t d_0(s)\,ds)`$, where $`d_0`$ is its sender decay rate.
Design the new trajectory by setting

```math
z_0=\sqrt{1-p+p u_0^2},\qquad
z_j=\sqrt p\,u_j\quad(j\ge1).
```

This begins with unit amplitude on the physical sender. The interior cap
follows from $`\|u\|_2\le1`$. Define a diagonal matrix $`D`$ and a new drift by

```math
D_{00}=\frac{\sqrt p\,u_0}{z_0},\qquad
D_{jj}=1\ (j\ge1),\qquad G_p=DGD.
```

The sender factor is in $`[0,1]`$ and is computable in advance. For every
finite time the denominator is positive. Congruence preserves passivity and
the directed sparsity, and the sender decay rate decreases to $`D_{00}^2d_0`$.
In the physical realization replace $`h,K`$ by $`DhD,KD`$.

Since $`Dz=\sqrt p\,u`$, the downstream equations hold immediately. The
sender equation follows from $`\dot z_0=-p d_0 u_0^2/z_0`$. Thus every
unconstrained receiver probability can be multiplied by exactly $`p`$ at
the same deadline, leaving the reserve on the original mode. Apply this to
the [moving pulse](result.md) to match the upper limit.

The launch identity holds at finite size. Optimality of the product concerns
the first arrival window only. It gives neither a finite-chain equality of
optima nor an arrival law for later crossings.

[Three-mode check](../verification/README.md) · [Reading bridge](../learning/README.md) · [Overview](../README.md)
