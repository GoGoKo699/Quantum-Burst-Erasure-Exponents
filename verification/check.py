#!/usr/bin/env python3
"""Exact finite checks for the layer-access and stabilizer-code claims."""

import argparse
from fractions import Fraction
from itertools import combinations, product
from math import exp, expm1, inf, isfinite, prod
from random import Random


def hazard_costs(layer_count, marks):
    """Return the least cover cost w(S) for each bit mask S."""
    if layer_count < 1:
        raise ValueError("The layer count must be positive.")

    size = 1 << layer_count
    exact_union = [inf] * size
    exact_union[0] = Fraction(0)
    for affected, cost in marks:
        cost = Fraction(cost)
        if not 0 < affected < size or cost <= 0:
            raise ValueError("Each mark needs a nonempty in-range mask and positive cost.")
        # Each mark appears at most once in a minimum cover.
        for union, old_cost in enumerate(exact_union.copy()):
            new_union = union | affected
            exact_union[new_union] = min(exact_union[new_union], old_cost + cost)

    cover = exact_union.copy()
    for layer in range(layer_count):
        bit = 1 << layer
        for subset in range(size):
            if not subset & bit:
                cover[subset] = min(cover[subset], cover[subset | bit])
    return cover


def complementary_cut(costs):
    """Return the optimum exponent and a minimizing layer partition."""
    full = len(costs) - 1
    left = min(range(len(costs)), key=lambda mask: max(costs[mask], costs[full ^ mask]))
    right = full ^ left
    return max(costs[left], costs[right]), left, right


def brute_cover_costs(layer_count, marks):
    costs = [inf] * (1 << layer_count)
    for count in range(len(marks) + 1):
        for chosen in combinations(marks, count):
            covered = 0
            cost = Fraction(0)
            for affected, mark_cost in chosen:
                covered |= affected
                cost += mark_cost
            for target in range(len(costs)):
                if target & covered == target:
                    costs[target] = min(costs[target], cost)
    return costs


def brute_two_covers(layer_count, marks):
    """Try assigning every mark to the left cover, right cover, or neither."""
    best = inf
    full = (1 << layer_count) - 1
    for assignment in product(range(3), repeat=len(marks)):
        covered = 0
        costs = [Fraction(0), Fraction(0)]
        for group, (affected, cost) in zip(assignment, marks):
            if group < 2:
                covered |= affected
                costs[group] += cost
        if covered == full:
            best = min(best, max(costs))
    return best


def require(condition, message):
    if not condition:
        raise AssertionError(message)


def check_cost_algorithms():
    mark_pool = [(mask, Fraction(mask + 2, 3)) for mask in range(1, 8)]
    cases = []
    for chosen in product((False, True), repeat=len(mark_pool)):
        cases.append((3, [mark for flag, mark in zip(chosen, mark_pool) if flag]))

    rng = Random(20261202)
    for layers in (1, 2, 4, 5, 6):
        for _ in range(12):
            size = 1 << layers
            masks = rng.sample(range(1, size), rng.randint(0, min(7, size - 1)))
            marks = [(mask, Fraction(rng.randint(1, 12), rng.randint(1, 6))) for mask in masks]
            cases.append((layers, marks))

    for layers, marks in cases:
        costs = hazard_costs(layers, marks)
        require(costs == brute_cover_costs(layers, marks), "Cover cost mismatch.")
        beta, _, _ = complementary_cut(costs)
        require(beta == brute_two_covers(layers, marks), "Complementary cut mismatch.")

        full = (1 << layers) - 1
        authorized = [mask for mask in range(full + 1) if costs[full ^ mask] < beta]
        require(all(a & b for a in authorized for b in authorized), "Disjoint authorized sets.")
        for a in authorized:
            for b in range(full + 1):
                if a & b == a:
                    require(b in authorized, "Nonmonotone access structure.")
    return len(cases)


def pauli_masks(word):
    x = sum(1 << index for index, letter in enumerate(word) if letter in "XY")
    z = sum(1 << index for index, letter in enumerate(word) if letter in "ZY")
    return x, z


def commutes(left, right):
    x, z = left
    a, b = right
    return ((x & b).bit_count() + (z & a).bit_count()) % 2 == 0


def logical_supports(generators):
    """Enumerate supports of centralizer Paulis outside the stabilizer group."""
    n = len(generators[0])
    checks = [pauli_masks(word) for word in generators]
    require(all(commutes(a, b) for a, b in combinations(checks, 2)), "Noncommuting checks.")
    stabilizers = {(0, 0)}
    for a, b in checks:
        stabilizers |= {(x ^ a, z ^ b) for x, z in stabilizers}
    require(len(stabilizers) == 1 << (n - 1), "Expected a one-qubit stabilizer code.")
    return {
        x | z
        for x, z in product(range(1 << n), repeat=2)
        if (x, z) not in stabilizers and all(commutes((x, z), check) for check in checks)
    }


def can_correct(erasures, supports):
    return all(erasures & support != support for support in supports)


def check_equal_share_thresholds(layer_count, marks):
    """Check every nonempty layer subset for a fatal unit-cost mark."""
    for selection in range(1, 1 << layer_count):
        losses_that_can_defeat_threshold = (selection.bit_count() + 1) // 2
        require(
            any(
                cost == 1 and (selection & affected).bit_count() >= losses_that_can_defeat_threshold
                for affected, cost in marks
            ),
            f"No fatal single mark for layer subset with mask {selection}.",
        )


def check_four_modules():
    marks = [(mask, Fraction(1)) for mask in (0b0011, 0b0101, 0b0110, 0b1000)]
    intensities = (Fraction(1, 2), Fraction(1, 2), Fraction(1, 2), Fraction(1))
    for bit in range(4):
        marginal = sum(rate for (mask, _), rate in zip(marks, intensities) if mask & (1 << bit))
        require(marginal == 1, "The per-module burst intensities differ.")

    costs = hazard_costs(4, marks)
    beta, _, _ = complementary_cut(costs)
    require(beta == 2, "Four-module exponent differs from 2 in units of the common cost.")
    supports = logical_supports(["XZZXI", "IXZZX", "XIXZZ", "ZXIXZ"])
    for erased in range(1 << 5):
        require(can_correct(erased, supports) == (erased.bit_count() <= 2), "Five-qubit erasure mismatch.")
    for erased in range(1 << 4):
        physical = erased & 0b0111
        if erased & 0b1000:
            physical |= 0b11000
        require(can_correct(physical, supports) == (costs[erased] < beta), "Four-layer access mismatch.")
    check_equal_share_thresholds(4, marks)


def check_fano():
    lines = {
        (1 << (a - 1)) | (1 << (b - 1)) | (1 << ((a ^ b) - 1))
        for a, b in combinations(range(1, 8), 2)
    }
    full = (1 << 7) - 1
    marks = [(full ^ line, Fraction(1)) for line in sorted(lines)]
    costs = hazard_costs(7, marks)
    beta, _, _ = complementary_cut(costs)
    require(beta == 2 and costs[full] == 3, "Fano cover cost mismatch.")

    checks = [
        "".join(letter if point & bit else "I" for point in range(1, 8))
        for letter in "XZ"
        for bit in (1, 2, 4)
    ]
    supports = logical_supports(checks)
    for erased in range(full + 1):
        has_surviving_line = any(erased & line == 0 for line in lines)
        require(can_correct(erased, supports) == has_surviving_line, "Steane erasure mismatch.")
        require(has_surviving_line == (costs[erased] < beta), "Fano access mismatch.")
    for bit in range(7):
        require(sum(bool(line & (1 << bit)) for line in lines) == 3, "Fano incidence mismatch.")
    check_equal_share_thresholds(7, marks)


def macro_failure(mean):
    """Four-module failure probability in the full-patch-only Poisson model."""
    inactive_pair = exp(-mean / 2)
    active_pair = -expm1(-mean / 2)
    active_four = -expm1(-mean)
    return (
        exp(-mean) * (3 * active_pair**2 * inactive_pair + active_pair**3)
        + active_four * active_pair * (1 + inactive_pair + inactive_pair**2)
    )


def check_macro_formula():
    # x is the probability that a given pair mark is absent, exp(-t/2).
    # Module 4's mark is absent with probability x^2.
    mark_effects = (0b00011, 0b00101, 0b00110, 0b11000)
    # Six rational points determine the degree-five probability polynomial.
    for x in (Fraction(0), Fraction(1, 7), Fraction(1, 3), Fraction(1, 2), Fraction(9, 10), Fraction(1)):
        inactive = (x, x, x, x**2)
        enumeration = Fraction(0)
        for enabled in product((False, True), repeat=4):
            loss = 0
            for present, affected in zip(enabled, mark_effects):
                if present:
                    loss |= affected
            if loss.bit_count() > 2:
                enumeration += prod(
                    1 - absent if present else absent
                    for present, absent in zip(enabled, inactive)
                )

        p = 1 - x
        formula = x**2 * (3 * p**2 * x + p**3) + (1 - x**2) * (1 - x**3)
        require(enumeration == formula == 1 - x**3 - 3 * x**4 + 3 * x**5, "Macro Poisson mismatch.")

    # Differentiate the polynomial at x = 1 and use x'(0) = -1/2.
    coefficients = {0: 1, 3: -1, 4: -3, 5: 3}
    first = sum(power * coefficient for power, coefficient in coefficients.items())
    second = sum(power * (power - 1) * coefficient for power, coefficient in coefficients.items())
    require(first == 0 and Fraction(second, 8) == Fraction(9, 4), "Incorrect small-mean coefficient.")
    require(abs(macro_failure(1e-6) / 1e-12 - 9 / 4) < 1e-5, "Numerical small-mean mismatch.")


def parse_mark(spec, layers):
    try:
        layer_spec, cost_spec = spec.split(":")
        affected = [int(item) for item in layer_spec.split(",")]
        cost = Fraction(cost_spec)
    except (ValueError, ZeroDivisionError) as error:
        raise ValueError("Use comma-separated layer numbers followed by a colon and a positive cost.") from error
    if len(affected) != len(set(affected)) or any(not 1 <= item <= layers for item in affected):
        raise ValueError("Each layer of a mark must occur once and be in range.")
    if cost <= 0:
        raise ValueError("Each mark cost must be positive.")
    return sum(1 << (item - 1) for item in affected), cost


def format_modules(mask, layers):
    return "{" + ", ".join(str(bit + 1) for bit in range(layers) if mask & (1 << bit)) + "}"


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--layers", type=int, help="Compute the exponent for this number of layers.")
    parser.add_argument("--mark", action="append", default=[], help="Affected layers and exact cost, such as 1,2:3/2.")
    parser.add_argument("--macro-mean", type=float, help="Evaluate the four-module macro-only example at mean t.")
    args = parser.parse_args()

    if args.layers is not None:
        if args.macro_mean is not None:
            parser.error("--macro-mean is for the built-in example only.")
        try:
            marks = [parse_mark(spec, args.layers) for spec in args.mark]
            costs = hazard_costs(args.layers, marks)
        except ValueError as error:
            parser.error(str(error))
        beta, left, right = complementary_cut(costs)
        print(f"Optimal exponent = {beta}")
        print(f"A minimizing cut is {format_modules(left, args.layers)} | {format_modules(right, args.layers)}")
        print(f"The two cover costs are {costs[left]} and {costs[right]}.")
        return

    if args.mark:
        parser.error("--mark requires --layers.")
    if args.macro_mean is not None and (not isfinite(args.macro_mean) or args.macro_mean < 0):
        parser.error("--macro-mean must be finite and nonnegative.")

    count = check_cost_algorithms()
    check_four_modules()
    check_fano()
    check_macro_formula()
    print(f"{count} hazard families passed exact cover, cut, and access checks.")
    print("Four modules passed all 16 grouped and 32 individual five-qubit erasure checks.")
    print("Seven modules passed all 128 Steane erasure checks.")
    print("Every nonempty module subset in both examples has a fatal mark for an equal-share threshold.")
    print("The macro-only Poisson enumeration agrees with the closed formula and the 9/4 coefficient.")
    if args.macro_mean is not None:
        print(f"Macro-only failure probability at t = {args.macro_mean:g} is {macro_failure(args.macro_mean):.12g}.")


if __name__ == "__main__":
    main()
