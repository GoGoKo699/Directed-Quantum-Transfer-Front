# How slow may an individual site become?

Use the [unequal-rate construction](unequal-rates.md) with reciprocal caps uⱼ=1/γⱼ, A=Σ′uⱼ, B²=Σ′uⱼ² and M=max uⱼ. The prime gives half weight to endpoints. If M/B → 0 the optimal probability at A+xB still tends to exp(−min(x,0)²) for fixed x, with no uniform bounds on the rates. One site can thus have a lifetime n^0.49 times the others. Time units may change with n.

## A local error estimate

The [weighted speed limit](unequal-rates.md) at a=max(0,−x)/B has Taylor remainder O(a³ M B²)=o(1). To attain it write e=M/B, set w=B e^(1/10), h=w log(1/e), and use the same cell lengths lⱼ=uⱼ/(1+a uⱼ), exterior grids and pulse. These choices give M ≪ w ≪ h ≪ B. Choose a=0 with idle time if possible. Otherwise solve Σ(interior) lⱼ+2h=A+xB. The endpoints contribute O(M) to A and O(M²) to B². Expansion at bounded aB gives aB=max(0,−x)+o(1) by monotonicity, since Σ′uⱼ³ ≤ MB².

The translated sech density and trapezoid weights pⱼ have total mass 1+O(M/w). The matched controls obey the original caps exactly. On an interior cell the third derivative estimate gives residual in the square-root amplitude at most C lⱼ² √pⱼ / w³. Integrate **one cell at a time**. The exponential tail gives ∫√pⱼ dt ≤ C√(lⱼw), even if the pulse traverses an arbitrarily long chain. The integrated Euclidean norm of all interior residuals is at most their summed integrals,

    C Σ lⱼ^(5/2) / w^(5/2) ≤ C √M B² / w^(5/2) = O(e^(1/4)).

For the two aggregated ends sum the density errors before dividing by the square root of the aggregate mass. The bound at each end is C M² √p_end / w³, plus the compensation term a√p_end. Its integral is O((M²/w³+a)(h+w))=o(1), since each end is occupied only during the guard and an exponential tail. Both boundary vectors approach their target site vectors. Contraction and variation of constants give the matching limit on undoing compensation.

## Why a dominant site can matter

Put reciprocal cap n² at the sender and one elsewhere. Then A is asymptotic to n²/2 and B to n²/√2. At x=0 the sender retains probability at least exp(−2A/n²), because its amplitude has no incoming drive. Passivity bounds transfer by 1−exp(−1)+o(1), strictly below unity. Thus the unrestricted front law cannot hold for all profiles. This example does not classify interior bottlenecks.

[Run the finite check](../verification/check_slow_sites.py) · [Project home](../README.md)
