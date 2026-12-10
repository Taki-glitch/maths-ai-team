#!/usr/bin/env python3
"""Vérification par code des questions flash S1 à S5 (09-questions-flash.md).

Usage : python3 -I 09-questions-flash-verif.py > 09-questions-flash-verif.out.txt
Calculs exacts avec decimal.Decimal et fractions.Fraction (aucun flottant).
"""
from decimal import Decimal as D
from fractions import Fraction as F

ERREURS = []


def ok(cond, msg):
    print(("OK    " if cond else "ECHEC ") + msg)
    if not cond:
        ERREURS.append(msg)


def euclide(a, b):
    q, r = divmod(a, b)
    assert a == b * q + r and 0 <= r < b
    return q, r


def fr(x):
    """Écriture française d'un décimal (virgule)."""
    s = format(D(x).normalize(), "f")
    return s.replace(".", ",")


# Nombres de l'évaluation à ne pas reprendre (05-plan-sequence.md § 3)
INTERDITS = [(247, 9), (4215, 7), (1958, 23), (350, 12), (260, 48), (D("13.8"), 6),
             (D("14.40"), 8), (D("5.70"), 3), (D("56.4"), 4), (D("87.5"), 7), (9, 4)]

DIVISIONS = []  # (dividende, diviseur) utilisées en questions flash

# Durées prévues (secondes) : installation + questions + rappel/transition
DUREES = {}

print("=== Séance 1 : sens de la division euclidienne, vocabulaire ===")
ok(7 * 8 == 56 and 7 * 10 - 7 * 2 == 56, "Q1  7 × 8 = 56 (procédure 70 − 14)")
ok(42 // 6 == 7 and 6 * 7 == 42 and 42 % 6 == 0, "Q2  combien de fois 6 dans 42 : 7")
DIVISIONS.append((42, 6))
ok(72 // 9 == 8 and 9 * 8 == 72, "Q3  72 ÷ 9 = 8")
DIVISIONS.append((72, 9))
ok(D("52.3") / 10 == D("5.23"), "Q4  52,3 ÷ 10 = 5,23")
DIVISIONS.append((D("52.3"), 10))
q, r = euclide(38, 5)
ok((q, r) == (7, 3) and 5 * 6 + 8 == 38 and 8 >= 5, "Q5  38 = 5 × 7 + 3 ; erreur attendue 5 × 6 + 8 (reste 8 ≥ 5)")
DIVISIONS.append((38, 5))
q, r = euclide(30, 4)
ok((q, r) == (7, 2) and 4 * 7 + 2 == 30, "Q6  30 bonbons pour 4 : 7 chacun, reste 2 (30 = 4 × 7 + 2)")
DIVISIONS.append((30, 4))
DUREES["S1"] = [30, 50, 60, 60, 70, 80, 90] + [40]  # installation, Q1..Q6, rappel ; transition

print("\n=== Séance 2 : technique posée (diviseur entier inférieur à 100) ===")
ok(24 * 4 == 96 and 24 * 2 * 2 == 96, "Q1  24 × 4 = 96 (double du double : 48 puis 96)")
ok(24 * 9 == 216 and 24 * 10 - 24 == 216, "Q2  24 × 9 = 216 (240 − 24)")
liste = [135, 240, 318, 407]
p2 = [n for n in liste if n % 2 == 0]
p5 = [n for n in liste if n % 5 == 0]
p10 = [n for n in liste if n % 10 == 0]
ok(p2 == [240, 318] and p5 == [135, 240] and p10 == [240],
   "Q3  divisibles par 2 : 240, 318 ; par 5 : 135, 240 ; par 10 : 240")
ok(184 // 8 == 23 and 184 % 8 == 0 and 160 // 8 + 24 // 8 == 23, "Q4  184 ÷ 8 = 23 (160 ÷ 8 + 24 ÷ 8 = 20 + 3)")
DIVISIONS.append((184, 8))
ok(132 // 4 == 33 and 132 % 4 == 0 and 132 // 2 == 66 and 66 // 2 == 33, "Q5  132 ÷ 4 = 33 (moitié 66, puis moitié 33)")
DIVISIONS.append((132, 4))
q, r = euclide(45, 6)
ok(6 * 7 == 42 < 45 < 48 == 6 * 8 and (q, r) == (7, 3), "Q6  42 < 45 < 48 ; 45 = 6 × 7 + 3")
DIVISIONS.append((45, 6))
DUREES["S2"] = [30, 50, 60, 80, 70, 60, 80] + [50]

print("\n=== Séance 3 : division décimale par un entier non nul inférieur à 10 ===")
ok(F(1, 100) == F(D("0.01")) and F(1, 10) == F(D("0.1")) and F(1, 1000) == F(D("0.001")),
   "Q1  1/100 = 0,01 (rappel 1/10 = 0,1 ; 1/1000 = 0,001)")
ok(D("8.3") / 100 == D("0.083"), "Q2  8,3 ÷ 100 = 0,083")
DIVISIONS.append((D("8.3"), 100))
ok(D(615) / 1000 == D("0.615"), "Q3  615 ÷ 1 000 = 0,615")
DIVISIONS.append((615, 1000))
ok(D("4.8") / 4 == D("1.2") and D(4) / 4 + D("0.8") / 4 == D("1.2") and D("1.2") * 4 == D("4.8"),
   "Q4  4,8 ÷ 4 = 1,2 (4 ÷ 4 + 8 dixièmes ÷ 4) ; vérif 1,2 × 4 = 4,8")
DIVISIONS.append((D("4.8"), 4))
ok(D("9.6") / 3 == D("3.2") and D("3.2") * 3 == D("9.6"), "Q5  9,6 ÷ 3 = 3,2 ; vérif 3,2 × 3 = 9,6")
DIVISIONS.append((D("9.6"), 3))
ok(D(5) / 2 == D("2.5") and 50 // 2 == 25 and D("2.5") * 2 == 5 and euclide(5, 2) == (2, 1),
   "Q6  5 ÷ 2 = 2,5 (50 dixièmes ÷ 2 = 25 dixièmes) ; division euclidienne 5 = 2 × 2 + 1")
DIVISIONS.append((5, 2))
DUREES["S3"] = [30, 50, 60, 60, 70, 60, 80] + [70]

print("\n=== Séance 4 : problèmes de division ===")
ok(54 // 6 == 9 and 54 % 6 == 0, "Q1  54 ÷ 6 = 9")
DIVISIONS.append((54, 6))
q, r = euclide(47, 6)
ok((q, r) == (7, 5), "Q2  47 = 6 × 7 + 5")
DIVISIONS.append((47, 6))
h, m = euclide(130, 60)
ok((h, m) == (2, 10), "Q3  130 min = 2 h 10 min (130 = 60 × 2 + 10)")
DIVISIONS.append((130, 60))  # conversion de durée, pas une division posée
ok(D(175) / 100 == D("1.75"), "Q4  175 cL = 1,75 L (175 ÷ 100)")
DIVISIONS.append((175, 100))
q, r = euclide(29, 4)
ok((q, r) == (7, 1) and q + (1 if r else 0) == 8, "Q5  29 = 4 × 7 + 1 : 8 tables (7 ne suffisent pas)")
DIVISIONS.append((29, 4))
ok(D(13) / 2 == D("6.5") and euclide(13, 2) == (6, 1), "Q6  13 € ÷ 2 = 6,50 € (et non « 6 reste 1 »)")
DIVISIONS.append((13, 2))
DUREES["S4"] = [30, 50, 60, 80, 60, 90, 70] + [40]

print("\n=== Séance 5 : ordre de grandeur, bilan ===")
ok(72 // 8 == 9 and 8 * 9 == 72, "Q1  72 ÷ 8 = 9")
DIVISIONS.append((72, 8))
ok(D(3400) / 1000 == D("3.4"), "Q2  3 400 ÷ 1 000 = 3,4")
DIVISIONS.append((3400, 1000))
ok(D(27) / 1000 == D("0.027") and D(27) / 1000 != D("0.27"), "Q3  Vrai/Faux 27 ÷ 1 000 = 0,27 : FAUX, 0,027")
DIVISIONS.append((27, 1000))
ok(400 < 487 < 500 and abs(500 - 487) < abs(487 - 400), "Q4  400 < 487 < 500 ; centaine la plus proche : 500")
ok(6 * 50 == 300 and 6 * 49 == 294 and abs(294 - 300) <= 10, "Q5  6 × 49 ≈ 6 × 50 = 300 (valeur exacte 294)")
ok(D(3000) / 6 == 500 and 30 // 6 == 5, "Q6  3 000 ÷ 6 = 500 (30 centaines ÷ 6 = 5 centaines)")
DIVISIONS.append((3000, 6))
DUREES["S5"] = [30, 50, 60, 60, 70, 60, 70] + [80]

print("\n=== Erreurs attendues et exemples cités dans le corrigé ===")
ok(5 * 6 + 8 == 38, "S1 Q5 erreur 38 = 5 × 6 + 8 (égalité juste, reste trop grand)")
ok(30 - 4 * 6 == 6, "S1 Q6 erreur reste 6 si quotient 6")
ok(24 * 4 - 10 == 86, "S2 Q1 erreur 86 (retenue oubliée)")
ok(6 * 8 - 3 == 45, "S2 Q6 erreur 45 = 6 × 8 − 3")
ok(6 * 8 - 1 == 47 and 6 * 6 + 11 == 47, "S4 Q2 erreurs 6 × 8 − 1 et 6 × 6 + 11 (égalités justes, forme fausse)")
ok(D(12) / 2 + D(1) / 2 == D("6.5") and D("6.50") * 2 == 13, "S4 Q6 procédure 6 + 0,50 ; vérif 6,50 × 2 = 13")
ok(500 - 487 == 13 and 487 - 400 == 87, "S5 Q4 écarts 13 et 87")
ok(D("0.27") * 1000 == 270, "S5 Q3 contrôle 0,27 × 1 000 = 270")
ok(3180 // 6 == 530 and len(str(3180 // 6)) == 3, "S5 Q6 exemple 3 180 ÷ 6 = 530, proche de 500, 3 chiffres")

print("\n=== Contrôles transversaux ===")
for s, d in DUREES.items():
    ok(sum(d) == 8 * 60, f"{s} : durée totale {sum(d)} s = 8 min (durée prévue au plan)")
    ok(5 <= len(d) - 2 <= 10, f"{s} : {len(d) - 2} questions (entre 5 et 10)")

# Diviseur : à un chiffre (CM) sauf 10, 100, 1 000 (automatismes) et 60 (conversion de durée)
for a, b in DIVISIONS:
    ok(b <= 9 or b in (10, 100, 1000, 60), f"diviseur {b} dans {fr(a)} ÷ {b} : cadre CM")
    ok((a, b) not in INTERDITS and (D(a), D(b)) not in [(D(x), D(y)) for x, y in INTERDITS],
       f"{fr(a)} ÷ {b} n'est pas un calcul de l'évaluation")

print()
print("TOUT EST VERIFIE" if not ERREURS else f"{len(ERREURS)} ECHEC(S) : {ERREURS}")
