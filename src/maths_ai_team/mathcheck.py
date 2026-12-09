"""Petits contrôles SymPy pour les agents (règle transversale 5 : « mathématiques vérifiées »).

Ce module est un outil d'appoint : il ne remplace aucun script du professeur.
"""
from __future__ import annotations

from fractions import Fraction

import sympy as sp
from sympy.parsing.sympy_parser import parse_expr


def same_value(a: str, b: str) -> bool:
    """Vrai si les deux expressions sont égales symboliquement (ex. '(x+1)**2' et 'x**2+2*x+1')."""
    return sp.simplify(parse_expr(a) - parse_expr(b)) == 0


def solve(equation: str, variable: str = "x") -> list[sp.Expr]:
    """Résout `gauche = droite` (écrit « gauche = droite ») ; renvoie les solutions exactes."""
    if "=" not in equation:
        raise ValueError("L'équation doit contenir « = »")
    gauche, droite = equation.split("=", 1)
    x = sp.Symbol(variable)
    return sp.solve(sp.Eq(parse_expr(gauche), parse_expr(droite)), x)


def bareme_total(points: list[str | int | float], attendu: str | int | float = 20) -> tuple[Fraction, bool]:
    """Somme exacte des points d'un barème (décimales avec virgule acceptées) et égalité à l'attendu."""
    def conv(v):
        return Fraction(str(v).replace(",", "."))

    total = sum((conv(p) for p in points), Fraction(0))
    return total, total == conv(attendu)
