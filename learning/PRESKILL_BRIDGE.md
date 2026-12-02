# From Preskill’s error correction chapter to correlated burst erasures

The educational anchor is John Preskill, [*Quantum Information*, Chapter 7, “Quantum Error Correction”](https://www.preskill.caltech.edu/ph219/chap7_26_6A.pdf), March 2026 draft. The sections below supply the quantum error-correction background. The [model](../science/model.md), [theorem](../science/theorem.md), and [finite-size analysis](../science/finite-size.md) give the project’s spatial probability and optimization arguments.

| Idea | Preskill sections | What it explains here |
|---|---|---|
| Reference and erasure | §§7.3.3–7.3.4 and 7.4.2 | What the decoder must restore and why knowledge of erased locations matters. |
| Fidelity and no-cloning | §§7.5.1 and 7.9.2 | Why two disjoint sets of modules cannot both recover the same unknown quantum state. |
| Exact share recovery | §§7.11–7.12 | Why three of the five physical shares reconstruct a qubit even when they sit on fewer than three modules. |
| Two levels of coding | §7.17 | How a local patch protects a share of a code that spans the modules. |
| Logical strings and duality | §§7.18.1–7.18.3 and 7.20.1 | How the support of an erased logical operator becomes a geometric crossing. The project supplies the planar boundary argument. |

## The preservation test

Imagine that a memory stores an unknown qudit. To test the entire channel, start with that qudit maximally entangled with a reference `R` that the encoder, noise and decoder never touch. For logical dimension $`q`$, the target is the normalized state

```math
|\Phi\rangle_{RA}
  =q^{-1/2}\sum_{a=0}^{q-1}|a\rangle_R|a\rangle_A .
```

Restoring this state certifies exact recovery for arbitrary inputs, including those entangled with an outside system. If the memory receives a classical report that a set of data systems was erased, its quantum input to recovery is the marginal on the remaining systems. Exact recovery from that marginal is equivalent to the erased systems carrying no correlations with the reference. Preskill derives this decoupling condition and the erasure recovery criterion in §§7.3.3–7.3.4. Here, the *probability of imperfect recovery* depends on which erased supports occur together.

## A whole-module loss becomes a bound on every code

Let $`S^c`$ denote the complement of a module set $`S`$. If a rare event wipes out all of $`S`$, recovery can use only the remaining quantum data in $`S^c`$ and a classical flag. Consider the two hypothetical decoders from $`S`$ and $`S^c`$ separately. They can run jointly on their disjoint inputs. If their output systems are $`A`$ and $`B`$, let $`P=\Phi_{RA}\otimes I_B`$ and $`Q=\Phi_{RB}\otimes I_A`$, with $`\Phi=|\Phi\rangle\langle\Phi|`$. Contracting the two maximally entangled vectors gives $`\|PQ\|=1/q`$, so $`\|P+Q\|=1+1/q`$. Their reference fidelities sum to at most $`1+1/q`$. At least one erased side has conditional infidelity of at least $`(1-1/q)/2`$.

This is the quantitative version of the no-cloning argument in §7.9.2. It allows imperfect decoders, arbitrary mixed encodings and different recovery maps for different flags. If the two sides are erased at rates proportional to $`L^{-a}`$ and $`L^{-b}`$, at least one incurs constant conditional infidelity. Even the less probable loss then contributes at order $`L^{-\max(a,b)}`$.

## The geometry supplies the exponents

A marked burst affects all modules in one set $`T`$ on the same disk. A disk of radius comparable to $`L`$ can erase a whole patch. Its center has an area of order $`L^2`$ in which to land, while its radius lies in the tail at order $`L^{-\alpha_T}`$ under the two-sided power bounds. The resulting event has order $`L^{-\gamma_T}`$ with $`\gamma_T=\alpha_T-2`$. Distinct active types are independent, so their probabilities multiply and their exponent costs add. Correlations *within* a type are exact in the model because one disk is shared across all of its modules.

A whole-side erasure therefore has a contribution from any collection of marked types whose union covers that side. The least expensive cover, in exponent units, has cost $`w(S)`$. The strongest complementary-set bound uses

```math
\beta_*=\min_{S\subseteq[m]}\max\{w(S),w(S^c)\}.
```

The construction matches this bound. An outer quantum secret-sharing code authorizes surviving module sets $`A`$ with $`w(A^c)<\beta_*`$. All these sets intersect each other: if two were disjoint, their complements would jointly cover all modules, forcing a complementary pair with both costs below $`\beta_*`$. The existence of a sharing code for this access structure uses [Gottesman’s realization theorem](../references/RELATED_WORK.md). Preskill’s threshold example shows how a sharing decoder works when authorization is purely by share count.

Each outer share has local planar code protection. First decode each local patch from its flagged losses, and report a missing share if the local pattern admits no exact recovery. Next recover the outer state from the surviving modules if they are authorized. Enlarging disk footprints by a constant lattice spacing converts logical erasure strings into continuous crossing paths. At low intensity, chains of small disks that cross a patch can be suppressed below the leading large-burst probability. The [proof](../science/theorem.md) separates these two mechanisms.

## A four-module calculation

Take the active marks $`\{1,2\},\{1,3\},\{2,3\},\{4\}`$. The first three have intensity $`\lambda/2`$ each and the last has intensity $`\lambda`$. They share a radius law with exponent $`\alpha`$. On each module the incident processes superpose to the same marginal disk process, of intensity $`\lambda`$.

Assign one share of the five-qubit code to each of modules 1, 2 and 3, and assign two shares to module 4. Each share is carried by one local patch. When one large mark causes a complete loss of all its marked patches, at most two shares are erased and the three surviving shares recover the input. For example, erasing modules 1 and 2 leaves the share on module 3 and the two on module 4. Erasing only module 4 leaves the three shares on modules 1 through 3. Combining any two distinct marks erases at least three shares, so one may choose a pair of marks to produce a failure with order $`L^{-2(\alpha-2)}`$. The complementary partition $`\{1,2\}\mid\{3,4\}`$ has cover costs $`\alpha-2`$ and $`2(\alpha-2)`$. No complementary pair can be covered by one mark per side, so these costs determine $`\beta_*`$.

A code that treats every kept module as an equal threshold share must authorize more than half of any chosen subset. On a subset of one or two modules, some single mark removes at least one. Every subset of three or four contains at least two modules among 1, 2 and 3, and their pair mark removes both. In each case some single mark leaves too few equal shares. Using just one local patch attains the baseline exponent $`\alpha-2`$. The five-qubit construction uses five local patches on four modules, with a fixed per-module overhead. It doubles the exponent in patch width in this model. A finite-size comparison also depends on the footprint law and constants, as shown in the [finite-size analysis](../science/finite-size.md).

Continue with the [30 milestones](MILESTONES.md) or run the [finite checks](../verification/README.md).
