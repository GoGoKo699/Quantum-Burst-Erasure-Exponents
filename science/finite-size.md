# Finite-size bounds and examples

The bounds below use Poisson means and a bound on collective crossings by small disks. They apply to the full spatial model at finite $`L`$. The four-module example then isolates an exact formula for the separate model with only full-module bursts.

## Count the large marks

Let $`\mathcal M`$ be the active mark family. For $`p=(p_T)_{T\in\mathcal M}`$, let $`U(p)`$ be the union of marks selected by independent Bernoulli variables of probabilities $`p_T`$. The probability of any test on $`U(p)`$ is computable by summing over the $`2^{|\mathcal M|}`$ possible selections.

Use lower witness disks with centers in $`Q_L`$ and actual radii at least $`2L`$. Each such disk erases every register in its marked modules. For upper witnesses, use all enlarged disks of radius $`\widehat R_T=R_T+1>r`$ meeting $`Q_L`$. The corresponding Poisson means are

```math
\begin{aligned}
\mu_T^- &= \lambda_T L^2 \Pr(R_T\ge 2L),\\
\mu_T^+(r) &=\lambda_T\,\mathbb E\!\left[
  (L^2+4L\widehat R_T+\pi\widehat R_T^2)
  \mathbf1_{\{\widehat R_T>r\}}\right].
\end{aligned}
```

The second formula uses the area of the square extended by a disk. Set $`p_T^\pm=1-e^{-\mu_T^\pm}`$. Write $`\mathcal A`$ for the authorized survivor sets of the [chipwise-first construction](theorem.md#encoding-and-recovery), and define

```math
H_{\mathcal A}(p)=\Pr(U(p)^c\notin\mathcal A).
```

Let $`P_{\rm rej}`$ be the probability that the construction rejects its set of unflagged modules. Then

```math
H_{\mathcal A}(p^-)
\ \le\ P_{\rm rej}\
\le\ \min\{1,H_{\mathcal A}(p^+(r))+B(r,L)\},
```

where $`B(r,L)`$ bounds the probability of a spanning path in the union of all truncated enlarged disks. For the lower bound, an unauthorized full-module erasure set remains unauthorized if additional modules are flagged. For the upper bound, if the union of the large marks is allowed, rejection needs a local crossing on some module outside that union. The path on any such module lies inside the unlabelled union of small disks. The construction's entanglement infidelity, when it outputs the maximally mixed state on rejection, is $`(1-q^{-2})P_{\rm rej}`$.

For an arbitrary architecture, put $`P_S^-=\Pr(S\subseteq U(p^-))`$. The no-cloning inequality gives a separate lower bound on entanglement infidelity.

```math
\epsilon_{\rm any} \ \ge\
(1-q^{-1})
\max_{S\subseteq[m]}
\frac{P_S^- P_{S^c}^-}{P_S^-+P_{S^c}^-},
```

where a zero denominator gives zero. To see this, let $`\delta_S`$ and $`\delta_{S^c}`$ be the best-case conditional infidelities when just the indicated half is fully erased. They sum to at least $`1-q^{-1}`$, and the unconditional infidelity is at least the maximum of $`P_S^-\delta_S`$ and $`P_{S^c}^-\delta_{S^c}`$. Minimizing that maximum with the sum constraint gives the bound. No disjointness of the two physical witness events is required.

## Compute the crossing term

Choose $`r_0\ge1`$ and put $`r_j=10^j r_0`$. Let $`\lambda=\sum_T\lambda_T`$. These values bound the local annulus probabilities in the [crossing argument](theorem.md#why-truncated-disks-rarely-span).

```math
\begin{aligned}
u_0 &= 1-\exp(-36r_0^2\lambda),\\
u_{j+1}&=\min\!\left\{1,\ 12800 u_j^2
+1-\exp\!\left[-3600r_j^2
  \sum_T\lambda_T\Pr(\widehat R_T>r_j)\right]\right\}.
\end{aligned}
```

For $`r=r_j\le(L-2)/16`$, take $`n=\lfloor(L-2)/(2r)\rfloor-1`$. A path crossing boundaries separated by at least $`L-2`$ passes through a simple chain of at least $`n`$ coarse cells in its middle half. Every such cell has a local annulus crossing, since the path reaches an endpoint outside its radius-$`2r`$ square. At least $`\lceil n/49\rceil`$ cell events use disjoint Poisson center boxes. One valid bound is

```math
B(r,L)=\min\!\left\{
1,\ (\lceil L/r\rceil+2)^2\,8^{n}\,
u_j^{\lceil n/49\rceil}\right\}.
```

For larger $`r`$, use the bound 1. One may minimize the upper bound over eligible scales. The recurrence is deliberately conservative and can give a trivial bound at practical patch sizes. The large-mark polynomial alone does not bound the rate from above unless the crossing term is included.

## Four modules with identical marginals

Use active marks $`\{1,2\},\{1,3\},\{2,3\}`$ at intensity $`\lambda/2`$ each and $`\{4\}`$ at intensity $`\lambda`$, with a common radius law of exponent $`\alpha>2`$. Each module individually sees a Poisson process at intensity $`\lambda`$ and the same radius law. The pair marks create the distinction between the modules. Put $`\gamma=\alpha-2`$.

No two active marks cover all modules. Three suffice, so no bipartition has both sides of cost $`\gamma`$, and some bipartition has costs $`\gamma`$ and $`2\gamma`$. Thus $`\beta_*=2\gamma`$. Encode with the five-qubit $`[[5,1,3]]`$ code. Put one share on each of modules 1, 2 and 3, and two shares on module 4. Any one active mark erases two shares, which the code corrects. Two distinct pair marks erase three shares, and a pair mark together with the fourth-module mark erases four. Both are fatal for exact recovery. The code uses five protected shares over four modules, with two surface-code patches on module 4. [Laflamme et al., *Perfect Quantum Error Correcting Code*](https://doi.org/10.1103/PhysRevLett.77.198).

A symmetric threshold scheme on $`s`$ modules requires a strict majority of its shares for recovery. On any chosen subset with $`s=1`$ or 2, some mark erases at least one chosen module. A subset with $`s=3`$ or 4 includes at least two among modules 1, 2 and 3, and a pair mark erases both. Thus a full-footprint event from a single active mark leaves a sub-threshold set, which carries no logical information in a perfect threshold scheme. The best such exponent is $`\gamma`$, achieved by using a single module and its planar patch. The same obstruction applies to a genuinely permutation-symmetric fidelity profile, since two disjoint sub-threshold sets have the same optimum fidelity and obey the [no-cloning inequality](theorem.md#converse).

### Exact probability for full-module bursts

Restrict the process to full-module events with Poisson means $`t/2`$ for the three pair marks and $`t`$ for the fourth-module mark. For example one can use just the lower witness disks above, with $`t=\lambda L^2\Pr(R\ge2L)`$. Set $`p=1-e^{-t/2}`$. Failure occurs when there are at least two distinct pair marks and no fourth-module mark, or when the fourth-module mark and at least one pair mark occur. The exact probability is

```math
P_{\rm full}
=e^{-t}\,[3p^2(1-p)+p^3]
+(1-e^{-t})[1-(1-p)^3]
=\frac{9}{4}t^2+O(t^3).
```

Repeated events with the same mark count once toward the erased module set. The coefficient $`9/4`$ is for the full-module rejection probability. Partial footprints and collective crossings enter the separate full-spatial bounds above.

### A finite patch with certified improvement

For a finite cutoff, a disk-chain count gives a second choice for $`B(r,L)`$. Let $`\Lambda=\sum_T\lambda_T`$, and let $`\nu`$ be the intensity-weighted mixture of the enlarged-radius laws, restricted to $`s\le r`$ without renormalizing. Write $`m_j=\int s^j\,d\nu(s)`$. A crossing between boundaries separated by at least $`L-2`$ contains a chain of at least $`n=\lceil (L-2)/(2r)\rceil`$ distinct intersecting disks. This follows by summing the diameters along a chain connecting the two boundary segments. Each segment has length at most $`L`$.

Count the first $`n`$ disks of any such chain using the Poisson factorial moment formula. The first center lies within distance $`s`$ of the starting segment, a region of area at most $`A(s)=2Ls+\pi s^2`$. Successive centers lie within distance $`s+t`$, so their integration contributes at most $`2\pi(s^2+t^2)`$. The rank-two kernel $`K(s,t)=2\pi\Lambda(s^2+t^2)`$ on $`L^2(\nu)`$ has norm $`\kappa=2\pi\Lambda(m_2+\sqrt{m_0m_4})`$, from the eigenvalues on the span of $`1`$ and $`s^2`$. The expected count for one orientation is bounded by $`\Lambda\langle A,K^{n-1}1\rangle`$. Applying Cauchy–Schwarz and adding the two orientations yields

```math
B(r,L)=\min\left\{1,\ 2\Lambda
\sqrt{m_0(4L^2m_2+4\pi Lm_3+\pi^2m_4)}\,\kappa^{n-1}\right\}.
```

For the four-module example, take the Pareto law $`\Pr(R>u)=u^{-3}`$ for $`u\ge1`$, $`L=1000`$, per-module intensity $`\lambda=5\times10^{-5}`$ and cutoff $`r=99`$. Use unit enlargement, so $`R\le98`$ for the small disks. The moments are $`m_j=3\int_1^{98}(u+1)^j u^{-4}\,du`$. For $`j=0,1,2`$, define $`b_j=3\int_{98}^\infty(u+1)^j u^{-4}\,du`$. Then $`\mu_T^+=\lambda_T(L^2 b_0+4L b_1+\pi b_2)`$. These integrals use the binomial theorem and power integrals, with a logarithm when the integrand term has exponent $`-1`$. They give $`n=6`$, $`\kappa<0.02060`$, $`B<4.926\times10^{-9}`$ and $`H_{\mathcal A}(p^+)<1.800\times10^{-8}`$. The five-share scheme therefore has entanglement infidelity below $`1.720\times10^{-8}`$.

For the lower comparison, a disk covers the square if its center is within $`R-L/\sqrt2`$ of the square center and $`R\ge L/\sqrt2`$. The mean count of such disks of mark $`T`$ is $`\lambda_T\pi\mathbb E[(R-L/\sqrt2)_+^2]`$. The Pareto integral here is $`\mathbb E[(R-L/\sqrt2)_+^2]=\sqrt2/L`$. Every equal-share threshold subset has a defeating single mark, with intensity at least $`\lambda/2`$. Its covering event has probability at least $`1-\exp(-\pi\lambda/(\sqrt2 L))>1.1107\times10^{-7}`$. For an exact threshold secret-sharing code, the unauthorized survivors carry no information about the input. The infidelity is therefore greater than $`8.330\times10^{-8}`$ in the binary case. The separation also holds for codes with best recovery fidelity invariant under permuting the selected modules. On the covering event the survivor set is no larger than its complement. By symmetry and monotonicity its fidelity is at most that of the complementary set, and the two fidelities sum to at most $`1+1/q`$ by the [converse](theorem.md#converse). This gives binary infidelity greater than $`2.776\times10^{-8}`$. The parameters specify a finite mathematical example in the ideal storage model.

## Seven modules with one share each

The Fano plane offers an equal-marginal example with one qubit share per module. Label seven modules by its points and assign equal intensities and radius laws to the seven marks that are complements of its lines. Every module lies in four marks. Two marked sets cannot cover all modules because their complementary lines intersect, and three can. The resulting optimum is $`2\gamma`$.

Use the Steane code. Each Fano line is an authorized survivor set. Equivalently, the code corrects an erased set whenever it contains no Fano line, including each of the four-point marks here. This erasure structure is due to the code and is stated explicitly by Song and Cao. The comparison here changes the footprint law while keeping identical module marginals. [Song and Cao, *Arithmetic of qudit dimensions governs erasure correction on the Fano plane and stabilizer-state entanglement*](https://arxiv.org/abs/2610.18905).

On any nonempty subset of size $`s`$, the mean number of modules hit by a uniformly drawn mark is $`4s/7>(s-1)/2`$. Some mark therefore erases at least $`\lceil s/2\rceil`$ modules from that subset. A symmetric threshold scheme on that subset can have exponent at most $`\gamma`$. A single module attains $`\gamma`$.
