# Finite verification

Run the checks from the repository root with Python 3.10 or newer.

```sh
python3 verification/check.py
python3 verification/finite_patch.py
```

The verifier compares the minimum covering costs and complementary cut against exhaustive mark assignments on small instances. It checks the access conditions, enumerates logical Pauli supports of the standard five-qubit and Steane codes, and compares their correctable erasures with the marked-layer examples. It also checks the Poisson formula for a model in which each mark covers the whole patch, including its leading $`9t^2/4`$ term. The finite checks use exact rational arithmetic for costs and the Poisson comparison polynomial. A separate numerical check evaluates the exponential formula at small $`t`$. [Finite-size bounds and examples](../science/finite-size.md)

Compute the exponent and a minimizing cut for the four-module example with unit costs.

```sh
python3 verification/check.py --layers 4 --mark 1,2:1 --mark 1,3:1 --mark 2,3:1 --mark 4:1
```

Layer indices start at 1. Costs can be integers, fractions, or decimals. An infinite exponent indicates a layer that appears in none of the supplied marks. The cover computation uses $`2^m`$ states for $`m`$ layers.

Evaluate the full-patch-only failure probability at a specified per-module Poisson mean.

```sh
python3 verification/check.py --macro-mean 0.1
```

The spatial scaling law uses an analytical crossing bound at low intensity. The Poisson formula above applies to the full-patch-only model. The finite-patch command evaluates the separate spatial crossing and Poisson mark bounds for the Pareto example with 45-digit decimal arithmetic. [Optimal spatial error exponent](../science/theorem.md) · [Pareto example](../science/finite-size.md#a-finite-patch-with-certified-improvement)
