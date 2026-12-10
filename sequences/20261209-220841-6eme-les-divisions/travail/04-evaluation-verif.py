#!/usr/bin/env python3
"""Vérification par code de l'évaluation « Les divisions » (6ème).
Mission 20261209-220841-6eme-les-divisions, étape 04-evaluation.
Recalcule chaque résultat (divmod pour les divisions euclidiennes, Decimal pour
les divisions décimales), contrôle le cadre du programme (division euclidienne :
diviseur entier < 100 ; division décimale : diviseur entier non nul < 10) et
vérifie que le barème totalise exactement 20 points (bonus à part).
Usage : python3 -I 04-evaluation-verif.py
"""
from decimal import Decimal as D
from fractions import Fraction

erreurs = []

def ok(cond, msg):
    print(("OK   " if cond else "ECHEC") + " " + msg)
    if not cond:
        erreurs.append(msg)

def euclid(a, b, q_att, r_att, label):
    ok(isinstance(b, int) and 0 < b < 100, f"{label} : diviseur {b} entier et < 100 (cadre 6ème)")
    q, r = divmod(a, b)
    ok((q, r) == (q_att, r_att), f"{label} : {a} = {b} x {q} + {r}, reste {r} < {b} (attendu q={q_att}, r={r_att})")
    ok(b * q + r == a and 0 <= r < b, f"{label} : égalité de contrôle {b} x {q} + {r} = {b*q+r}")
    return q, r

def decimale(a, b, att, label):
    ok(isinstance(b, int) and 0 < b < 10, f"{label} : diviseur {b} entier non nul et < 10 (cadre 6ème)")
    res = D(a) / D(b)
    # division qui « s'arrête » : le quotient exact est décimal
    fr = Fraction(D(a)) / b
    den = fr.denominator
    while den % 2 == 0: den //= 2
    while den % 5 == 0: den //= 5
    ok(den == 1, f"{label} : quotient décimal exact (la division s'arrête)")
    ok(res == D(att), f"{label} : {a} ÷ {b} = {res.normalize()} (attendu {att})")
    return res

print("=== Exercice 1 : division euclidienne ===")
euclid(247, 9, 27, 4, "Ex1 Q1 (vocabulaire)")
euclid(4215, 7, 602, 1, "Ex1 Q2a")
euclid(1958, 23, 85, 3, "Ex1 Q2b")
print("     Multiples de 23 utiles (coup de pouce) :", [23 * k for k in range(1, 10)])

print("=== Exercice 2 : division décimale ===")
for a, b, att in (("45.6", 10, "4.56"), ("7.2", 100, "0.072"), ("318", 1000, "0.318")):
    r = D(a) / D(b)
    ok(r == D(att), f"Ex2 Q1 : {a} ÷ {b} = {r.normalize()} (attendu {att})")
decimale("87.5", 7, "12.5", "Ex2 Q2a")
decimale("9", 4, "2.25", "Ex2 Q2b")
og = D(56) / 4
ok(og == 14, "Ex2 Q3 : ordre de grandeur 56 ÷ 4 = 14, donc 1,41 est aberrant")
decimale("56.4", 4, "14.1", "Ex2 Q3 (quotient correct)")
ok(D("1.41") * 4 != D("56.4"), "Ex2 Q3 : 4 x 1,41 = 5,64 ≠ 56,4 (virgule mal placée)")

print("=== Exercice 3 : problèmes, division euclidienne ===")
q, r = euclid(350, 12, 29, 2, "Ex3 Q1 (croissants, quotition)")
q, r = euclid(260, 48, 5, 20, "Ex3 Q2 (cars, quotition)")
cars = q + (1 if r else 0)
ok(cars == 6, f"Ex3 Q2 : reste non nul donc {cars} cars nécessaires")
ok(48 * 5 < 260 <= 48 * 6, "Ex3 Q2 : 5 cars (240 places) insuffisants, 6 cars (288 places) suffisants")

print("=== Exercice 4 : problèmes, division décimale ===")
decimale("13.8", 6, "2.3", "Ex4 Q1 (corde, partition, en m)")
p8 = decimale("14.40", 8, "1.8", "Ex4 Q2 (lot de 8, en €)")
p3 = decimale("5.70", 3, "1.9", "Ex4 Q2 (lot de 3, en €)")
ok(p8 < p3, "Ex4 Q2 : 1,80 € < 1,90 €, le lot de 8 est le plus avantageux")

print("=== Bonus ===")
sol = [n for n in range(0, 200) if n // 7 == 12]
ok(sol == list(range(84, 91)), f"Bonus : entiers de quotient 12 dans la division par 7 : {sol}")

ok(divmod(91, 7) == (13, 0), "Bonus : 91 = 7 x 13, ne convient pas")
euclid(942, 23, 40, 22, "Extension (quotient 40, plus grand reste)")

print("=== Barème ===")
bareme = {
    "Communiquer (toute la copie)": [2],
    "Exercice 1": [1, 1.5, 1.5, 1],
    "Exercice 2": [1.5, 1, 1, 1.5],
    "Exercice 3": [1.5, 2.5],
    "Exercice 4": [0.5, 1, 2.5],
}
entete = {"Communiquer (toute la copie)": 2, "Exercice 1": 5, "Exercice 2": 5, "Exercice 3": 4, "Exercice 4": 4}
for k, v in bareme.items():
    ok(sum(v) == entete[k], f"{k} : détail {v} = {sum(v)} = en-tête {entete[k]}")
total = sum(sum(v) for v in bareme.values())
ok(total == 20, f"Total du barème = {total} (bonus de 1 point à part)")

# Niveaux par exercice : bornes de points cohérentes (couvrent 0..max sans trou)
niveaux = {5: [(0, 1), (1.5, 2.5), (3, 4), (4.5, 5)], 4: [(0, 1), (1.5, 2), (2.5, 3), (3.5, 4)]}
for mx, nv in niveaux.items():
    pas = [x / 2 for x in range(0, int(mx * 2) + 1)]
    couverts = [p for p in pas if sum(lo <= p <= hi for lo, hi in nv) == 1]
    ok(couverts == pas, f"Niveaux pour un exercice sur {mx} : chaque note au demi-point a un niveau unique")

print()
print("RESULTAT :", "TOUT EST VERIFIE" if not erreurs else f"{len(erreurs)} ECHEC(S)")
raise SystemExit(1 if erreurs else 0)
