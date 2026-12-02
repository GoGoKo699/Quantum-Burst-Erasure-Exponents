# Learning milestones

The first 12 milestones build the quantum recovery and spatial probability tools. The next 18 follow the complementary-erasure bound, the matching code, and the four-module test of what the exponent means. Start with the [Preskill bridge](PRESKILL_BRIDGE.md) for the single educational anchor and its section guide.

## Background and preliminaries

### M01 · Why use a reference to test storage?

**Target.** Explain how a maximally entangled input detects loss of coherence and correlations across the full logical space.

**Dependencies and connection.** Start with one unknown state. Introduce an untouched reference to make storage a channel task.

**Sources.** Preskill §7.3.3 and [the preservation test](PRESKILL_BRIDGE.md#the-preservation-test).

### M02 · What does an erasure flag reveal?

**Target.** Describe the surviving quantum marginal and the classical record accompanying it. Distinguish knowing the position of missing data from knowing its state.

**Dependencies and connection.** M01. Specify the data on which a recovery map can act.

**Sources.** Preskill §§7.3.4 and 7.4.2 and [model](../science/model.md).

### M03 · What must the erased subsystem forget?

**Target.** Explain why exact reversal is possible precisely when the erased subsystem decouples from the reference.

**Dependencies and connection.** M01–M02. Turn a statement about an unknown input into a property of the reference and erased data.

**Sources.** Preskill §§7.3.3–7.3.4 and [the preservation test](PRESKILL_BRIDGE.md#the-preservation-test).

### M04 · How is imperfect recovery scored?

**Target.** Interpret entanglement infidelity as the failure probability of a test against the target maximally entangled state. Explain why conditional infidelities average over input-independent erasure flags.

**Dependencies and connection.** M01–M03. Give exact and approximate recovery a common score.

**Sources.** Preskill §7.5.1 and [model](../science/model.md).

### M05 · How does an erased support affect a code?

**Target.** Explain why a stabilizer erasure is recoverable when its support contains no nontrivial logical Pauli. Relate distance to a guarantee for any set below a given size.

**Dependencies and connection.** M02–M03. Connect correctability to support patterns that will later carry geometry.

**Sources.** Preskill §§7.4.1–7.4.2 and 7.10.4 and [theorem](../science/theorem.md).

### M06 · Why must exact recovery sets intersect?

**Target.** Explain how independent decoders on two disjoint recovery sets would clone an unknown input.

**Dependencies and connection.** M01 and M03. Convert no-cloning into a constraint on which groups of hardware can reconstruct the state.

**Sources.** Preskill §7.9.2 and [the complementary-module argument](PRESKILL_BRIDGE.md#a-whole-module-loss-becomes-a-bound-on-every-code).

### M07 · What is a quantum access structure?

**Target.** Explain authorization and monotonicity, and identify why two disjoint authorized groups are forbidden.

**Dependencies and connection.** M03 and M06. Describe exact recovery in terms of sets of surviving shares.

**Sources.** Preskill §7.12 and [related work](../references/RELATED_WORK.md).

### M08 · What does the five-qubit code recover?

**Target.** Explain why any three shares of the $`[[5,1,3]]`$ code recover one logical qubit after two located erasures.

**Dependencies and connection.** M05–M07. Provide the concrete outer code for the four-module example.

**Sources.** Preskill §§7.11–7.12 and [four-module calculation](PRESKILL_BRIDGE.md#a-four-module-calculation).

### M09 · How do two levels of coding compose?

**Target.** Trace the protection of an outer share through a local inner encoder, and the return of decoded shares to the outer decoder.

**Dependencies and connection.** M02 and M07–M08. Prepare the architecture in which the local output is a recovered share or an erasure flag.

**Sources.** Preskill §7.17 and [theorem](../science/theorem.md).

### M10 · When does a planar erasure span a logical operator?

**Target.** Relate support of an erased primal or dual logical string to a crossing between corresponding planar boundaries.

**Dependencies and connection.** M05 and M09. Translate exact local correctability into a spatial event.

**Sources.** Preskill §§7.18.1–7.18.3 and 7.20.1 and [planar crossing argument](../science/theorem.md).

### M11 · What makes the footprints correlated?

**Target.** Distinguish one disk with a multi-module mark from multiple independently drawn disks. Explain why the single-module marginal discards the grouping information.

**Dependencies and connection.** M02 and M10. Specify which spatial errors happen together.

**Sources.** [Model](../science/model.md) and [geometry in the bridge](PRESKILL_BRIDGE.md#the-geometry-supplies-the-exponents).

### M12 · Why does an area factor change the radius exponent?

**Target.** Combine a patch-scale radius tail with the planar area in which a disk center can land. Obtain the burst cost $`\gamma_T=\alpha_T-2`$.

**Dependencies and connection.** M10–M11. Join the erasure support condition and the footprint law to predict the scale of a macroscopic fault.

**Sources.** [Model](../science/model.md) and [geometric estimate](../science/theorem.md).

## Narrative and innovation

### M13 · Which devices and operations share the same comparison?

**Target.** Specify the fixed module count, aligned planar regions, single storage window, erasure flags and absence of protected side quantum storage.

**Dependencies and connection.** M04, M09 and M11. Fix the recovery interface for both the code and the converse.

**Sources.** [Model](../science/model.md).

### M14 · How can several marks erase a chosen module set?

**Target.** Find a collection of marks whose union contains a specified set. Add their radius exponent costs and minimize over all such collections.

**Dependencies and connection.** M11–M13. Pass from one large disk to the cost $`w(S)`$ of covering a full side.

**Sources.** [Model](../science/model.md) and [finite-size analysis](../science/finite-size.md).

### M15 · Why compare complementary module sets?

**Target.** Identify two whole-side losses whose surviving systems are disjoint. Explain why it suffices to compare partitions even when candidate recovery sets omit modules.

**Dependencies and connection.** M06–M07 and M14. Align geometrically affordable erasures with the quantum no-cloning constraint.

**Sources.** [Complementary-module argument](PRESKILL_BRIDGE.md#a-whole-module-loss-becomes-a-bound-on-every-code) and [theorem](../science/theorem.md).

### M16 · How large must one side’s conditional error be?

**Target.** Use two reference-overlap projectors to explain the fidelity sum bound $`1+1/q`$ and the conditional infidelity lower bound $`(1-1/q)/2`$ on one side.

**Dependencies and connection.** M04 and M15. Turn the exact no-cloning obstruction into a quantitative statement valid for approximate recovery.

**Sources.** Preskill §7.9.2 and [converse](../science/theorem.md).

### M17 · Why take the maximum within each cut and the minimum over cuts?

**Target.** Bound average error even when the poorer decoder belongs to the rarer of the two losses. Explain why selecting the strongest cut gives $`\min_S\max\{w(S),w(S^c)\}`$.

**Dependencies and connection.** M12 and M14–M16. Combine unavoidable conditional error with spatial loss probability.

**Sources.** [Converse](../science/theorem.md) and [finite-size lower bound](../science/finite-size.md).

### M18 · Which survivor sets should the code authorize?

**Target.** Derive the rule $`w(A^c)<\beta_*`$ and show that enlarging $`A`$ preserves authorization. Explain how a disjoint authorized pair would violate the cut bound.

**Dependencies and connection.** M07 and M14–M17. Convert the upper limit on reliability into a feasible decoding specification.

**Sources.** [Theorem](../science/theorem.md) and [geometry in the bridge](PRESKILL_BRIDGE.md#the-geometry-supplies-the-exponents).

### M19 · How do authorized sets become a quantum code?

**Target.** Explain which part of the construction follows from the realization theorem for quantum secret sharing and why the local share dimensions may be fixed as the patches grow.

**Dependencies and connection.** M07 and M18. Build the outer encoder from the specified access structure.

**Sources.** Preskill §7.12, [related work](../references/RELATED_WORK.md) and [theorem](../science/theorem.md).

### M20 · How do local losses become outer erasure flags?

**Target.** Trace one share through a planar patch, its local flag-conditioned recovery, and a final authorized-set check. State what is counted in the construction.

**Dependencies and connection.** M09–M10 and M19. Turn physical loss patterns into the module inputs of the sharing decoder.

**Sources.** Preskill §7.17 and [achievability](../science/theorem.md).

### M21 · Why split the disk law at a radius cutoff?

**Target.** Explain how the union of large disk marks controls where macroscopic losses can arise, leaving a separate small-disk crossing event on other modules.

**Dependencies and connection.** M10–M12 and M20. Reduce many possible erasure patterns to two probability estimates.

**Sources.** [Achievability](../science/theorem.md) and [finite-size analysis](../science/finite-size.md).

### M22 · How does low intensity control chains of small disks?

**Target.** Explain how a path through many cells forces crossings of separated local annuli, and why finite-range dependence lets some probabilities multiply.

**Dependencies and connection.** M10 and M21. Control collective loss by disks individually smaller than the patch scale.

**Sources.** [Crossing estimate](../science/theorem.md) and [finite-size analysis](../science/finite-size.md).

### M23 · When can the large marks defeat the outer code?

**Target.** Show that the union of observed large marks must cover a module set of cost at least $`\beta_*`$ before this event defeats authorization.

**Dependencies and connection.** M14, M18 and M21–M22. Relate sums of independent rare-event costs to the code’s access rule.

**Sources.** [Achievability](../science/theorem.md).

### M24 · Which probability law is sharp?

**Target.** Put the converse and construction together. Distinguish a two-sided power estimate from a logarithmic exponent for regularly varying radius tails.

**Dependencies and connection.** M17 and M20–M23. Explain why the same exponent governs the best encoder and the exhibited decoder.

**Sources.** [Model](../science/model.md) and [theorem](../science/theorem.md).

### M25 · How can equal module marginals hide different burst risks?

**Target.** Compute the four marginal intensities from the three pair marks and one singleton mark, then identify the different joint failure patterns.

**Dependencies and connection.** M11 and M14. Build an example in which each module sees the same disk process in isolation.

**Sources.** [Four-module calculation](PRESKILL_BRIDGE.md#a-four-module-calculation) and [finite-size analysis](../science/finite-size.md).

### M26 · Why place two shares on module 4?

**Target.** Check share counts for each of the four complete single-mark erasures. Derive the exponent $`2(\alpha-2)`$ from the complementary cut and find the matching code.

**Dependencies and connection.** M08 and M24–M25. Use the access structure to choose a concrete placement of five shares on four modules.

**Sources.** Preskill §§7.11–7.12, [four-module calculation](PRESKILL_BRIDGE.md#a-four-module-calculation) and [finite checks](../verification/README.md).

### M27 · Why does every equal-share threshold on a subset lose an exponent?

**Target.** Check subsets of sizes one through four. Find a single mark that removes at least half the kept modules, up to integer rounding, and identify the best such threshold baseline.

**Dependencies and connection.** M06 and M25–M26. Relate the gain to which modules carry the recoverable shares.

**Sources.** [Four-module calculation](PRESKILL_BRIDGE.md#a-four-module-calculation) and [finite-size analysis](../science/finite-size.md).

### M28 · What does the exact whole-module probability measure?

**Target.** Separate cases where the singleton process occurs and where it does not. Derive the quadratic rare-event term for the model that counts only complete-module shocks.

**Dependencies and connection.** M14 and M25–M26. Translate the leading order into a finite calculation without merging whole-module and partially intersecting disks.

**Sources.** [Finite-size analysis](../science/finite-size.md) and [finite checks](../verification/README.md).

### M29 · Why can patch sizes with the same exponent perform differently?

**Target.** Explain the effects of geometric constants, patch placement and the small-disk crossing term on finite-size estimates. Keep the ideal endpoint assumptions and physical share count visible.

**Dependencies and connection.** M20–M24 and M28. Interpret what can be computed from supplied radius laws and what needs hardware data.

**Sources.** [Finite-size analysis](../science/finite-size.md) and [model](../science/model.md).

### M30 · What determines reliability across modules?

**Target.** Reconstruct the path from marked footprints through full-side covers and no-cloning to a feasible recovery rule. Explain where the result applies and what changes if spatial registration, burst statistics, or the recovery interface changes.

**Dependencies and connection.** M24 and M26–M29. Connect the optimal exponent to code placement, comparison baselines and the spatial assumptions behind the theorem.

**Sources.** [Theorem](../science/theorem.md), [finite-size analysis](../science/finite-size.md) and [related work](../references/RELATED_WORK.md).
