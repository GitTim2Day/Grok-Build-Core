"""Relationship-first order. Trapezoidal panel count from the known error bound.

The integral he started was not finished: no function, no interval, no epsilon.
The check below is only the bound. It is not his example.

|E| <= (b-a)^3 * M / (12 * n^2)
Choose the smallest integer n whose bound is at most the justified accuracy.
Then stop. Do not continue until convergence.
If M or the accuracy is missing, refuse.
"""

from fractions import Fraction


ORDER = (
    ("Generate numerous candidates", "Establish valid mathematical boundaries"),
    ("Test each candidate", "Eliminate incompatible candidates upfront"),
    ("Repeatedly adjust parameters", "Derive parameters from existing relationships"),
    ("Use predetermined computational precision", "Establish necessary precision from measurement uncertainty"),
    ("Recalculate previously solved relationships", "Retrieve validated SVCT references"),
    ("Continue until convergence", "Stop when the justified accuracy is achieved"),
)


def panels(span, second_bound, accuracy):
    span = Fraction(span)
    second_bound = Fraction(second_bound)
    accuracy = Fraction(accuracy)
    if span <= 0 or second_bound < 0 or accuracy <= 0:
        raise ValueError("boundary not established")
    if second_bound == 0:
        return 1
    # n^2 >= span^3 * M / (12 * accuracy)
    need = (span ** 3) * second_bound / (12 * accuracy)
    n = 1
    while Fraction(n * n) < need:
        n += 1
        if n > 1000000:
            raise RuntimeError("bound did not close")
    return n


def error_bound(span, second_bound, n):
    return (Fraction(span) ** 3) * Fraction(second_bound) / (12 * n * n)


def main() -> None:
    assert len(ORDER) == 6
    assert ORDER[0][0].startswith("Generate")
    assert ORDER[5][1].startswith("Stop when")

    # Bound check only. Not the unfinished example.
    # span 2, |f''| <= 12, justified accuracy 1.
    # need = 8. n=2 gives bound 2, which misses. n=3 gives 8/9, which holds.
    assert panels(2, 12, 1) == 3
    assert error_bound(2, 12, 2) == 2
    assert error_bound(2, 12, 3) == Fraction(8, 9)
    assert error_bound(2, 12, 3) <= 1
    assert error_bound(2, 12, 2) > 1
    # One pass at n=3 is enough. A fourth panel is not required by this bound.
    assert panels(2, 12, 1) == 3

    # Missing accuracy: do not start the search.
    refused = False
    try:
        panels(2, 12, 0)
    except ValueError:
        refused = True
    assert refused

    # Flat second derivative: one panel, no iteration.
    assert panels(2, 0, 1) == 1

    print("rows 6")
    print("bound-check n=3 error 8/9; n=2 refused; missing accuracy refused")
    print("example function not named")
    print("PASS")


if __name__ == "__main__":
    main()
