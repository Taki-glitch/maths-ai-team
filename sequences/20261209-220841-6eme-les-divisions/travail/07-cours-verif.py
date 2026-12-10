#!/usr/bin/env python3
"""Vérification par code de tous les exemples chiffrés de 07-cours.md (mission 6eme-les-divisions).
Usage : python3 -I 07-cours-verif.py > 07-cours-verif.out.txt
"""
from decimal import Decimal as D
import sys

ok = True
def check(label, cond):
    global ok
    print(("OK    " if cond else "ERREUR") + "  " + label)
    ok = ok and bool(cond)

def eucl(a, b):
    return a // b, a % b

def etapes_euclide(a, b):
    """Étapes de la division posée : (dividende partiel, chiffre du quotient, produit, reste)."""
    s = str(a); res = []; partiel = 0; commence = False
    for ch in s:
        partiel = partiel * 10 + int(ch)
        if not commence and partiel < b:
            continue
        commence = True
        q = partiel // b
        res.append((partiel, q, q * b, partiel - q * b))
        partiel -= q * b
    return res

def etapes_decimale(a: D, b: int, max_dec=4):
    """Étapes de la division décimale posée de a (décimal) par b (entier 1..9)."""
    ent, _, dec = str(a).partition(".")
    chiffres = list(ent); res = []; partiel = 0; commence = False
    for ch in chiffres:
        partiel = partiel * 10 + int(ch)
        if not commence and partiel < b:
            continue
        commence = True
        q = partiel // b; res.append((partiel, q, q * b, partiel - q * b, "partie entière")); partiel -= q * b
    i = 0
    while (partiel != 0 or i < len(dec)) and i < max_dec:
        ch = dec[i] if i < len(dec) else "0"
        partiel = partiel * 10 + int(ch)
        q = partiel // b; res.append((partiel, q, q * b, partiel - q * b, "après la virgule" + ("" if i < len(dec) else " (zéro ajouté)"))); partiel -= q * b
        i += 1
    return res, partiel

# Garde-fous programme et nombres de l'évaluation à ne pas réutiliser
EVAL = {(247, 9), (4215, 7), (1958, 23), (350, 12), (260, 48), (D("13.8"), 6), (D("14.40"), 8),
        (D("5.70"), 3), (D("56.4"), 4), (D("87.5"), 7), (9, 4), (D("45.6"), 10), (D("7.2"), 100), (318, 1000)}

print("=== Séance 1 : sens et vocabulaire ===")
check("Activité roses : 95 = 7 x 13 + 4", eucl(95, 7) == (13, 4) and 7 * 13 + 4 == 95)
check("95 roses = 13 x 7 roses + 4 roses (13 bouquets, 4 roses restantes)", 13 * 7 + 4 == 95 and 4 < 7)
check("Partition : 7 vases, 13 roses par vase, il reste 4 roses", 7 * 13 + 4 == 95)
check("Exemple 157 = 6 x 26 + 1", eucl(157, 6) == (26, 1))
check("Erreur : 157 = 6 x 25 + 7 est une égalité vraie mais 7 >= 6 (pas une division euclidienne)", 6 * 25 + 7 == 157 and not 7 < 6)
check("Remarque reste nul : 63 = 7 x 9 + 0", eucl(63, 7) == (9, 0))
check("Rouge (rappel plan) : 53 = 4 x 13 + 1", eucl(53, 4) == (13, 1))

print("=== Séance 2 : technique posée, diviseur entier < 100 ===")
check("Activité : 3 128 = 24 x 130 + 8", eucl(3128, 24) == (130, 8))
check("Exemple 6 345 / 21 : quotient 302, reste 3", eucl(6345, 21) == (302, 3))
et = etapes_euclide(6345, 21)
print("      étapes 6345/21 :", et)
check("Étapes 6 345 / 21 : 63 -> 3 (63, r 0) ; 4 -> 0 (0, r 4) ; 45 -> 2 (42, r 3)",
      et == [(63, 3, 63, 0), (4, 0, 0, 4), (45, 2, 42, 3)])
check("Multiples de 21 : 21, 42, 63, 84, 105, 126, 147, 168, 189", [21 * k for k in range(1, 10)] == [21, 42, 63, 84, 105, 126, 147, 168, 189])
check("Nombre de chiffres du quotient : 21 <= 63 (centaines) -> 3 chiffres", 21 <= 63 and 21 > 6 and len(str(6345 // 21)) == 3)
check("Ordre de grandeur : 6 300 / 21 = 300", 6300 // 21 == 300 and 6300 % 21 == 0)
check("Vérification : 21 x 302 + 3 = 6 345 et 3 < 21", 21 * 302 + 3 == 6345 and 3 < 21)
check("Erreur zéro oublié : 21 x 32 + 3 = 675 (différent de 6 345)", 21 * 32 + 3 == 675)
check("Diviseur 21 entier < 100", 21 < 100)

print("=== Séance 3 : division décimale, diviseur entier non nul < 10 ===")
check("Activité : 7 / 4 = 1,75 ; 7 = 4 x 1 + 3", D(7) / 4 == D("1.75") and eucl(7, 4) == (1, 3))
check("Activité : 43,2 / 8 = 5,4", D("43.2") / 8 == D("5.4"))
et, r = etapes_decimale(D(9855), 6)
print("      étapes 9855/6 :", et)
check("9 855 / 6 = 1 642,5", D(9855) / 6 == D("1642.5") and r == 0)
check("Étapes 9 855 / 6 : 9->1 r3 ; 38->6 r2 ; 25->4 r1 ; 15->2 r3 ; 30->5 r0",
      [(p, q, rr) for p, q, _, rr, _ in et] == [(9, 1, 3), (38, 6, 2), (25, 4, 1), (15, 2, 3), (30, 5, 0)])
check("Vérification : 1 642,5 x 6 = 9 855", D("1642.5") * 6 == 9855)
et, r = etapes_decimale(D("986.3"), 5)
print("      étapes 986,3/5 :", et)
check("986,3 / 5 = 197,26", D("986.3") / 5 == D("197.26") and r == 0)
check("Étapes 986,3 / 5 : 9->1 r4 ; 48->9 r3 ; 36->7 r1 ; 13->2 r3 ; 30->6 r0",
      [(p, q, rr) for p, q, _, rr, _ in et] == [(9, 1, 4), (48, 9, 3), (36, 7, 1), (13, 2, 3), (30, 6, 0)])
check("Vérification : 197,26 x 5 = 986,3", D("197.26") * 5 == D("986.3"))
check("Erreur virgule : 19,726 x 5 = 98,63 (différent de 986,3) ; ordre de grandeur 1 000 / 5 = 200",
      D("19.726") * 5 == D("98.63") and 1000 / 5 == 200)
check("Remarque : 10 / 3 = 3 reste 1 à chaque étape (3,333...)", eucl(10, 3) == (3, 1) and all(eucl(10, 3)[1] * 10 // 3 == 3 for _ in range(3)))
check("3 x 3,33 = 9,99 (différent de 10)", 3 * D("3.33") == D("9.99"))
check("Diviseurs 6, 5, 4, 8 entiers non nuls < 10", all(0 < b < 10 for b in (6, 5, 4, 8)))

print("=== Séance 4 : problèmes ===")
check("Jus : 1,5 L = 150 cL ; 150 / 8 = 18,75 cL", D("1.5") * 100 == 150 and D(150) / 8 == D("18.75"))
check("Vérification : 8 x 18,75 = 150", 8 * D("18.75") == 150)
check("Verres : 1,25 L = 125 cL ; 125 = 20 x 6 + 5", D("1.25") * 100 == 125 and eucl(125, 20) == (6, 5))
check("Bus : 536 = 45 x 11 + 41 -> 12 bus", eucl(536, 45) == (11, 41) and 41 > 0 and 11 + 1 == 12)
check("12 bus suffisent (12 x 45 = 540 >= 536), 11 non (495 < 536)", 12 * 45 == 540 >= 536 and 11 * 45 == 495 < 536)
check("Tissu : 15,60 / 3 = 5,2 m", D("15.60") / 3 == D("5.2") and 3 * D("5.2") == D("15.6"))
check("Durée : 195 min = 60 x 3 + 15 -> 3 h 15 min", eucl(195, 60) == (3, 15))

print("=== Séance 5 : ordre de grandeur ===")
check("75,5 / 5 = 15,1 ; ordre de grandeur 75 / 5 = 15", D("75.5") / 5 == D("15.1") and 75 / 5 == 15)
check("1,51 incohérent : 5 x 1,51 = 7,55", 5 * D("1.51") == D("7.55"))
check("4 872 / 8 = 609 ; ordre de grandeur 4 800 / 8 = 600", eucl(4872, 8) == (609, 0) and 4800 // 8 == 600)
check("69 incohérent : 8 x 69 = 552", 8 * 69 == 552)
check("5 628 / 28 = 201 ; ordre de grandeur 5 600 / 28 = 200", eucl(5628, 28) == (201, 0) and 5600 // 28 == 200 and 5600 % 28 == 0)
check("63,6 / 6 = 10,6 ; ordre de grandeur 60 / 6 = 10", D("63.6") / 6 == D("10.6") and 60 / 6 == 10)

print("=== Garde-fous ===")
utilises = {(95, 7), (157, 6), (63, 7), (53, 4), (3128, 24), (6345, 21), (7, 4), (D("43.2"), 8), (9855, 6),
            (D("986.3"), 5), (10, 3), (150, 8), (125, 20), (536, 45), (D("15.60"), 3), (195, 60),
            (D("75.5"), 5), (4872, 8), (5628, 28), (D("63.6"), 6)}
check("Aucun couple de l'évaluation réutilisé", not ({(D(str(a)), b) for a, b in utilises} & {(D(str(a)), b) for a, b in EVAL}))
check("Tous les diviseurs entiers < 100 (euclidienne)", all(isinstance(b, int) and 0 < b < 100 for _, b in utilises))
check("Divisions décimales posées : diviseur entier non nul < 10",
      all(0 < b < 10 for b in (4, 8, 6, 5, 3)))

print("TOUT EST VERIFIE" if ok else "ECHEC")
sys.exit(0 if ok else 1)
