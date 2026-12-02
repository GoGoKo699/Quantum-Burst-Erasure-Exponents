# Model and scope

Consider a quantum memory on $`m`$ modules with a fixed logical dimension $`q\ge2`$. Each module occupies a copy of the square $`Q_L=[0,L]^2`$. An encoding can put any number of finite-dimensional quantum registers inside those squares. It retains no quantum side system outside the modules. The decoder can use arbitrary joint quantum operations on surviving registers and can read the erasure locations. The converse also allows it to read the full classical burst record.

## Spatial erasures

Each active mark $`T\subseteq[m]`$ is nonempty and has an intensity $`\lambda_T>0`$. Its centers form a stationary Poisson point process on the plane. A center draws an independent radius $`R_T`$ and erases, on every module in $`T`$, the registers whose coordinates lie in the resulting Euclidean disk. Distinct mark processes are independent. A single burst can erase the same footprint on several modules. Centers outside the square count if their disks reach it. Use the union of the losses during one storage interval.

For the power-law analysis, write $`\gamma_T=\alpha_T-2>0`$, where the radius-tail exponent satisfies $`\alpha_T>2`$. The strongest conclusion applies when

```math
\Pr(R_T>r)=\Theta(r^{-\alpha_T})
```

for every active mark. For regularly varying tails $`\Pr(R_T>r)=r^{-\alpha_T}\ell_T(r)`$ with positive slowly varying $`\ell_T`$, the same exponent holds, with possible slowly varying corrections. An unexposed module can store the state without loss in this model, so the theorem assumes the active marks cover all modules.

The mark family, radius laws and logical dimension stay fixed as $`L`$ grows. The achievability proof uses sufficiently small total intensity $`\sum_T\lambda_T`$. The erasures are input independent. Conditional on the burst record, the erased registers are traced out, and the flags contain no information about their quantum state.

## Resources and performance

We charge the number of modules, their side length and their quantum storage. The main construction uses a fixed number of logical shares on each module, encodes each share in a planar surface-code patch and uses $`O(L^2)`$ physical registers per module. A general access structure can require more than one share register per module. This overhead is finite for a fixed mark family and independent of $`L`$. The four- and seven-module examples specify the actual share counts.

We measure unconditional entanglement infidelity on a maximally entangled logical input. Encoding happens before the storage interval and recovery happens after it. The model has perfect heralds and ideal recovery operations, with joint operations available across modules. The resource claim is a spatial error exponent at fixed module count and constant share overhead. A circuit-level threshold, the cost and failure rate of cross-module gates, imperfect heralds, and recovery during the exposure window are separate questions. The power-law radius assumptions are model inputs.

[Optimal exponent](theorem.md) · [Finite-size bounds and examples](finite-size.md)
