# Quantum Burst Erasure Exponents

**How much can a modular quantum memory suppress logical errors when one burst can erase parts of several modules?** In the dilute regime, the optimal suppression exponent depends on which modules a burst can hit together. Identical exposure on individual modules can call for different codes.

For each possible affected set $`T`$, the burst radius has tail exponent $`\alpha_T>2`$. A disk large enough to cover a patch of side $`L`$ occurs with probability of order $`L^{-(\alpha_T-2)}`$ for a two-sided power tail. Let $`w(S)`$ be the least sum of these exponents over burst types whose union covers the modules in $`S`$. Then the best unconditional entanglement infidelity satisfies

```math
\epsilon_*(L)=\Theta(L^{-\beta_*}),\qquad
\beta_* = \min_{S\subseteq[m]}\max\{w(S),w(S^c)\}.
```

The sharp power law holds for two-sided power tails. Regularly varying tails give $`\epsilon_*(L)=L^{-\beta_*+o(1)}`$. A quantitative no-cloning bound applies to arbitrary encoders and joint decoders. To attain it, encode the logical state into quantum shares chosen for the burst law, protect each share with a local planar surface code, and use the heralded locations to recover the surviving shares. The construction uses $`O(L^2)`$ physical qubits per module and a fixed number of shares as $`L`$ grows.

## Four modules with equal exposure

Three burst types hit pairs among modules 1, 2 and 3. Each has half the intensity of the type that hits module 4 alone, and all four types share the same radius law. Every module therefore has the same individual burst process. A five-qubit code puts two shares on module 4 and one share on each other module. Each single burst type erases at most two shares even when its footprint covers the whole patch.

| Recovery design | Logical-error exponent |
| --- | --- |
| Equal-share threshold on any choice of modules, best case | $`\alpha-2`$ |
| Five-qubit code with shares distributed across all four modules | $`2(\alpha-2)`$ |

The [finite-size bounds](science/finite-size.md) include both large-footprint events and paths formed by smaller disks. For the worked Pareto example at $`L=1000`$, they place the five-share infidelity below $`1.720\times10^{-8}`$ and that of every exact equal-share threshold scheme above $`8.330\times10^{-8}`$. The model treats one storage interval with perfectly flagged erasures and ideal encoding and recovery. The radius tails are model inputs.

## Read the science

| Question | Start here |
| --- | --- |
| Which faults and resources enter the result? | [Model and scope](science/model.md) |
| What sets the exponent and how does a code attain it? | [Optimal spatial exponent](science/theorem.md) |
| How does patch size enter and what can identical marginals hide? | [Finite-size bounds and examples](science/finite-size.md) |
| Which ingredients were established previously? | [Related work](references/RELATED_WORK.md) |
| How can I check the discrete calculations? | [Verification](verification/README.md) |

## Learn and reproduce

The educational anchor is John Preskill’s *Quantum Information*, Chapter 7, March 2026 draft. The [source bridge](learning/PRESKILL_BRIDGE.md) connects erasure correction, no-cloning and secret sharing to the geometry. The [30 milestones](learning/MILESTONES.md) follow the proof from the prerequisites to the finite examples. The [reader guide](llms.txt) maps specific questions to the source files.

From the repository root, run

```bash
python3 verification/check.py
python3 verification/finite_patch.py
```

## Purpose and contact

This repository serves as a record of the work and a guide for the author’s self-directed learning. For discussion or potential collaboration, please contact Ruge Lin at [gogoko699@gmail.com](mailto:gogoko699@gmail.com).
