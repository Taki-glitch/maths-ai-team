from fractions import Fraction

import pytest

from maths_ai_team import mathcheck as m


def test_same_value():
    assert m.same_value("(x+1)**2", "x**2+2*x+1")
    assert not m.same_value("(x+1)**2", "x**2+1")


def test_solve_equation_degre_1():
    assert m.solve("3*x+5 = 20") == [5]


def test_solve_equation_sans_egal():
    with pytest.raises(ValueError):
        m.solve("3*x+5")


def test_bareme_total_20():
    total, ok = m.bareme_total(["2", "4,5", "5", "3,5", "5"])
    assert total == Fraction(20) and ok


def test_bareme_incoherent():
    total, ok = m.bareme_total([4.5, 3, 12])
    assert not ok and total == Fraction(39, 2)
