"""Regression tests for the calculator. Run: python3 test_calc.py"""

from calc import add, mul


def test_add():
    for a, b, want in [(2, 3, 5), (0, 0, 0), (-1, 1, 0), (7, 8, 15)]:
        got = add(a, b)
        assert got == want, "add(%s, %s) = %s, expected %s" % (a, b, got, want)


def test_mul():
    for a, b, want in [(2, 3, 6), (0, 5, 0), (-2, 3, -6)]:
        got = mul(a, b)
        assert got == want, "mul(%s, %s) = %s, expected %s" % (a, b, got, want)


if __name__ == "__main__":
    test_add()
    test_mul()
    print("all tests passed")
