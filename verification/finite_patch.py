"""Reproduce the full-spatial Pareto bounds in science/finite-size.md."""

from decimal import Decimal, localcontext
from math import comb


PI = Decimal("3.14159265358979323846264338327950288419716939937510")


def truncated_radius_moment(degree: int, cutoff: Decimal) -> Decimal:
    """Integral of 3 (u+1)^degree u^-4 over [1, cutoff]."""
    total = Decimal(0)
    for power in range(degree + 1):
        exponent = power - 3
        integral = (cutoff**exponent - 1) / exponent if exponent else cutoff.ln()
        total += 3 * comb(degree, power) * integral
    return total


def tail_radius_moment(degree: int, cutoff: Decimal) -> Decimal:
    """Integral of 3 (u+1)^degree u^-4 over [cutoff, infinity)."""
    return sum(
        3 * comb(degree, power) * cutoff ** (power - 3) / (3 - power)
        for power in range(degree + 1)
    )


def main() -> None:
    with localcontext() as context:
        context.prec = 45
        length = 1000
        radius = 99
        intensity = Decimal("5e-5")
        cutoff = Decimal(radius - 1)
        total_intensity = 5 * intensity / 2
        disk_count = (length - 2 + 2 * radius - 1) // (2 * radius)

        m0, _, m2, m3, m4 = [truncated_radius_moment(j, cutoff) for j in range(5)]
        kernel_norm = 2 * PI * total_intensity * (m2 + (m0 * m4).sqrt())
        initial_count = m0 * (4 * length**2 * m2 + 4 * PI * length * m3 + PI**2 * m4)
        crossing = 2 * total_intensity * initial_count.sqrt() * kernel_norm ** (disk_count - 1)

        b0, b1, b2 = [tail_radius_moment(j, cutoff) for j in range(3)]
        upper_mean = intensity * (length**2 * b0 + 4 * length * b1 + PI * b2)
        no_fourth = (-upper_mean).exp()
        pair = 1 - (-upper_mean / 2).exp()
        upper_rejection = no_fourth * pair**2 * (3 - 2 * pair)
        upper_rejection += (1 - no_fourth) * (1 - (-3 * upper_mean / 2).exp())

        lower_mean = PI * intensity / (Decimal(2).sqrt() * length)
        single_cover = 1 - (-lower_mean).exp()
        five_share_error = 3 * (upper_rejection + crossing) / 4
        threshold_error = 3 * single_cover / 4
        permutation_invariant_error = single_cover / 4

        checks = (
            ("Minimum chain length", disk_count, disk_count == 6),
            ("Kernel norm", kernel_norm, kernel_norm < Decimal("0.02060")),
            ("Small-disk crossing upper bound", crossing, crossing < Decimal("4.926e-9")),
            ("Large-mark rejection upper bound", upper_rejection, upper_rejection < Decimal("1.800e-8")),
            ("Single-mark covering lower bound", single_cover, single_cover > Decimal("1.1107e-7")),
            ("Five-share error upper bound", five_share_error, five_share_error < Decimal("1.720e-8")),
            ("Exact threshold error lower bound", threshold_error, threshold_error > Decimal("8.330e-8")),
            ("Permutation-invariant error lower bound", permutation_invariant_error,
             permutation_invariant_error > Decimal("2.776e-8")),
        )
        for label, value, passes in checks:
            if not passes:
                raise RuntimeError(f"{label} did not meet its displayed margin ({value:.9g})")
            print(f"{label} = {value:.9g}")


if __name__ == "__main__":
    main()
