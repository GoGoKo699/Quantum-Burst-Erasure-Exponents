# Optimal spatial error exponent

For any set of modules $`S`$, define the cost to cover it by active marks. The empty cover has cost zero.

```math
w(S)=
\min_{\mathcal C:\ S\subseteq\bigcup_{T\in\mathcal C}T}
\sum_{T\in\mathcal C}(\alpha_T-2),
\qquad
\beta_*=\min_{S\subseteq[m]}\max\{w(S),w(S^c)\}.
```

Under the [model assumptions](model.md), the smallest possible one-round logical entanglement infidelity is $`\Theta(L^{-\beta_*})`$ for two-sided power-law tails, and $`L^{-\beta_*+o(1)}`$ for positive regularly varying tails. The lower bound holds for arbitrary encodings and decoders. For sufficiently low total burst intensity, the construction below attains the scaling with $`O(L^2)`$ quantum storage per module.

## Converse

Fix a minimizing partition $`S\mid S^c`$. For each mark in a least-cost cover of one side, require one disk with center in $`Q_L`$ and radius at least $`2L`$. This event erases every register on the side. The Poisson means are $`\lambda_T L^2\Pr(R_T\ge2L)`$, and the distinct marks in the cover are independent. The event has probability $`\Omega(L^{-w(S)})`$ for the side $`S`$ under two-sided powers, and $`L^{-w(S)+o(1)}`$ for regularly varying tails. The same statements apply to $`S^c`$.

Let $`F_A`$ and $`F_B`$ be the best entanglement fidelities achievable by decoding from the two disjoint halves of an encoded memory, with all registers on the given half still present. The receivers can apply their channels simultaneously. On the two decoded outputs and their common reference, the projectors onto the two respective maximally entangled states have product norm $`1/q`$. The norm of their sum is $`1+1/q`$, so

```math
F_A+F_B\le 1+1/q.
```

After either half has been fully erased, further losses and the input-independent herald can be simulated from the other half. The full-erasure record therefore cannot yield a fidelity greater than the corresponding one-half optimum. At least one of the two full-erasure events incurs conditional infidelity at least $`(1-1/q)/2`$. Each event has probability at least order $`L^{-\beta_*}`$, with the exponent interpretation above in the regularly varying case. This gives a uniform lower bound over all encodings.

## Encoding and recovery

Authorize a survivor set $`A`$ when $`w(A^c)<\beta_*`$. This rule is monotone. If two authorized sets were disjoint, their erased complements $`E,F`$ would cover all modules. Then $`E^c\subseteq F`$ and both $`w(E)`$ and $`w(E^c)`$ would be below $`\beta_*`$, contradicting its definition. Gottesman's quantum secret-sharing theorem realizes any such monotone, no-cloning access structure. It allows an encoding with finitely many registers per module. [Gottesman, *Theory of quantum secret sharing*, Theorem 8](https://doi.org/10.1103/PhysRevA.61.042311).

Encode each module's share in a separate planar surface-code patch with scalar side length $`L`$. For a larger share, colocate a fixed number of copies of this patch. An exact erasure decoder either recovers all those share registers or flags the module. In an ordinary square patch, the erasures can prevent exact recovery only if they support a primal or dual logical path between opposite boundaries. Thus a flagged module must have an erased path spanning $`L-O(1)`$. Recover the logical state from the surviving authorized module set. If it is unauthorized, output a fresh maximally mixed logical state.

Choose a cutoff $`r=\epsilon L`$ within a constant factor, for a sufficiently small fixed $`\epsilon`$. Enlarge the footprints by a fixed lattice unit when estimating crossings, so a chain of erased edge positions gives a continuous path in the enlarged footprints. The mean number of enlarged disks of mark $`T`$ larger than $`r`$ and meeting the square is bounded by

```math
C\lambda_T\,\mathbb E[(L+R_T+1)^2
                       \mathbf1_{\{R_T+1>r\}}].
```

Integrating the radius tail gives $`O(L^{-\gamma_T})`$ for two-sided powers and $`L^{-\gamma_T+o(1)}`$ as an upper bound for the regularly varying case. If the union of observed large marks has cost at least $`\beta_*`$, those observed marks have total cost at least $`\beta_*`$. A union bound over subsets of distinct marks, using independent Poisson counts, gives the target order. Otherwise the union is an allowed erasure set. Any flagged module outside that union must have a spanning path made entirely of small disks. The estimate below makes this remaining probability smaller than any prescribed inverse power of $`L`$. That proves achievability.

## Why truncated disks rarely span

Superpose all mark processes, and use radii enlarged by one unit throughout this estimate. Let $`a(r)`$ be the probability of a connection from the max-norm square of radius $`r`$ about a test point to the boundary of the square of radius $`2r`$, using disks of radius at most $`r`$ with centers in the square of radius $`3r`$. For scales $`r_j=10^j r_0`$ with $`r_0\ge1`$, the recurrence

```math
a(10r)\le 12800\,a(r)^2+
3600 r^2\sum_T\lambda_T\Pr(R_T+1>r)
```

follows by first excluding every disk of radius greater than $`r`$ centered in the square of radius $`30r`$. With those disks excluded, any crossing at scale $`10r`$ gives crossings around separate test points on its two bounding shells. A grid of mesh $`r`$ covers the shells with 80 and 160 test centers, respectively. The two local center boxes of radius $`3r`$ are disjoint, so the two local events are independent. Multiplying their probabilities and summing over the test points gives the first term.

Write $`\lambda=\sum_T\lambda_T`$. For any fixed $`h`$ with $`0\lt h\lt\min_T\gamma_T`$, the tail term is at most $`C\lambda r^{-h}`$ for large enough fixed $`r_0`$. Also $`a(r_0)\le36\lambda r_0^2`$. An induction gives $`a(r_j)\le A\lambda r_j^{-h}`$ for sufficiently small $`\lambda`$. First take $`A`$ large enough for the initial term and for half the next-scale bound to cover the tail term. Then reduce $`\lambda`$ so that the squared term fits the other half at $`r_0`$, and hence at all larger scales.

Tile the plane by cells of side $`r_j\asymp\epsilon L`$. A truncated spanning path forces a chain of order $`L/r_j`$ distinct cells, each with a local annulus crossing. Of any $`n`$ distinct cells, at least $`n/49`$ have the same color in the periodic $`7\times7`$ coloring and thus have disjoint radius-$`3r_j`$ center boxes. After summing over starts and at most $`8^n`$ possible paths per start, the crossing probability is $`O(a(r_j)^{n/49})`$ for fixed $`\epsilon`$ and $`n`$ proportional to $`1/\epsilon`$. Choosing $`\epsilon`$ small enough makes this $`O(L^{-M})`$ for any fixed $`M`$. [Explicit finite-size bounds](finite-size.md).

## Relation to earlier results

Xu et al. use a surface code on each module followed by a cross-module erasure code. Their catastrophic events erase an entire module, their model ignores inter-module burst correlations, and their suppression law is in the event rate and recovery time. We use their architectural pattern to choose a geometry-dependent recovery access structure and prove its optimal exponent in spatial size. [Xu et al., *Distributed Quantum Error Correction for Chip-Level Catastrophic Errors*](https://doi.org/10.1103/PhysRevLett.129.240502).

Duminil-Copin, Raoufi and Tassion prove subcritical heavy-tail one-arm asymptotics for Poisson–Boolean percolation. Here the elementary dilute annulus estimate provides a bound on truncated crossings. The marked full-module events and the complementary-partition converse determine the quantum reliability exponent. [*Subcritical phase of d-dimensional Poisson–Boolean percolation and its vacant set*](https://doi.org/10.5802/ahl.43).
