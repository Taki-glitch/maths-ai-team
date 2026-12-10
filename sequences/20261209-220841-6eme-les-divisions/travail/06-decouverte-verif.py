#!/usr/bin/env python3
"""Vérification de toutes les valeurs numériques de 06-decouverte.md (activités de découverte S1 à S5).

Exécution : python3 -I 06-decouverte-verif.py > 06-decouverte-verif.out.txt
Contrôles : calculs exacts (Fraction), cadre du programme (diviseur entier < 100 en euclidienne,
diviseur entier non nul < 10 en décimale), non-réutilisation des nombres de l'évaluation.
"""
from fractions import Fraction as F

ok = True


def chk(label, cond):
    global ok
    print(("OK   " if cond else "ECHEC"), label)
    ok = ok and bool(cond)


def eucl(a, b, q, r, maxdiv=100):
    chk(f"{a} = {b} x {q} + {r} (diviseur entier < {maxdiv}, reste < diviseur)",
        a == b * q + r and 0 <= r < b and 0 < b < maxdiv and (a // b, a % b) == (q, r))


def dec(a, b, q):
    a, q = F(a), F(q)
    chk(f"{float(a)} / {b} = {float(q)} exact (diviseur entier non nul < 10)",
        a / b == q and isinstance(b, int) and 0 < b < 10)


def etapes(a, b):
    """Étapes de la division posée d'un entier a par b : (partiel, chiffre, reste)."""
    s, res, r = str(a), [], 0
    for c in s:
        p = r * 10 + int(c)
        res.append((p, p // b, p % b))
        r = p % b
    return res


NOMBRES_EVAL = {(247, 9), (4215, 7), (1958, 23), (350, 12), (260, 48), ("13.8", 6), ("14.40", 8),
                ("5.70", 3), ("56.4", 4), ("87.5", 7), (9, 4)}
utilises = []

print("== S1 : Les roses ==")
eucl(95, 7, 13, 4, 10)
utilises.append((95, 7))
mult7 = [7 * k for k in range(1, 15)]
chk(f"bande des multiples de 7 : {mult7}", mult7[-1] == 98 and mult7[12] == 91)
chk("12 bouquets : 95 - 84 = 11 roses, 11 >= 7 donc on peut faire un bouquet de plus", 95 - 7 * 12 == 11 and 11 >= 7)
chk("soustractions itérées : 13 fois 7 retirés de 95 laissent 4", 95 - 13 * 7 == 4)
chk("calculatrice 95 / 7 = 13,57... (non décimal, ne s'arrête pas)", F(95, 7).denominator == 7 and int(95 / 7 * 100) == 1357)
chk("distribution : 10 roses par vase utilisent 70 roses, il en reste 25", 95 - 7 * 10 == 25)

print("== S2 : Les cartes postales ==")
eucl(3128, 24, 130, 8)
utilises.append((3128, 24))
mult24 = [24 * k for k in range(1, 10)]
chk(f"table des multiples de 24 : {mult24}", mult24 == [24, 48, 72, 96, 120, 144, 168, 192, 216])
chk("ordre de grandeur : 24 x 100 = 2400 <= 3128 < 24000 = 24 x 1000 donc quotient à 3 chiffres",
    24 * 100 <= 3128 < 24 * 1000 and len(str(3128 // 24)) == 3)
et = etapes(3128, 24)
print("     étapes (partiel, chiffre, reste) :", et)
chk("étapes posées : 31 -> 1 reste 7 ; 72 -> 3 reste 0 ; 8 -> 0 reste 8",
    et[1:] == [(31, 1, 7), (72, 3, 0), (8, 0, 8)])
chk("24 x 1 = 24 ; 24 x 3 = 72", 24 * 1 == 24 and 24 * 3 == 72)
chk("erreur zéro oublié : 24 x 13 + 8 = 320 (différent de 3128)", 24 * 13 + 8 == 320 != 3128)
chk("vérification : 24 x 130 = 3120 ; 3120 + 8 = 3128", 24 * 130 == 3120 and 3120 + 8 == 3128)
chk("Vert : 24 x 5 = 120 puis 24 x 10 = 240 ; 24 x 100 = 2400", 24 * 5 == 120 and 24 * 10 == 240 and 24 * 100 == 2400)

print("== S3 : Partager 7 euros ==")
dec(7, 4, "1.75")
eucl(7, 4, 1, 3, 10)
eucl(30, 4, 7, 2, 10)          # 3 euros = 30 pièces de 10 centimes
eucl(20, 4, 5, 0, 10)          # 2 pièces de 10 c = 20 pièces de 1 c
chk("3 euros = 30 pièces de 10 c ; 20 c = 20 pièces de 1 c", 3 * 100 // 10 == 30 and 2 * 10 == 20)
chk("1 euro + 7 x 10 c + 5 x 1 c = 1,75 euro", F(1) + 7 * F(1, 10) + 5 * F(1, 100) == F("1.75"))
chk("vérification : 1,75 x 4 = 7", F("1.75") * 4 == 7)
chk("en centimes : 700 / 4 = 175", 700 / 4 == 175 and 700 % 4 == 0)
chk("erreur : '1 reste 3' ou '1,3' : 1,3 x 4 = 5,2 (différent de 7)", F("1.3") * 4 == F("5.2"))
dec("43.2", 8, "5.4")
eucl(43, 8, 5, 3, 10)
eucl(32, 8, 4, 0, 10)          # 3 unités + 2 dixièmes = 32 dixièmes
chk("vérification : 5,4 x 8 = 43,2", F("5.4") * 8 == F("43.2"))
chk("erreur virgule : 0,54 x 8 = 4,32 et 54 x 8 = 432", F("0.54") * 8 == F("4.32") and 54 * 8 == 432)
chk("ordre de grandeur : 40 / 8 = 5", 40 // 8 == 5)
utilises += [(7, 4), ("43.2", 8)]

print("== S4 : Le jus d'orange ==")
chk("1,5 L = 150 cL ; 1,25 L = 125 cL", F("1.5") * 100 == 150 and F("1.25") * 100 == 125)
dec(150, 8, "18.75")
eucl(150, 8, 18, 6, 10)
eucl(60, 8, 7, 4, 10)
eucl(40, 8, 5, 0, 10)
chk("vérification A : 18,75 x 8 = 150", F("18.75") * 8 == 150)
eucl(125, 20, 6, 5)
chk("B : 6 verres pleins (6 x 20 = 120 cL, il reste 5 cL < 20)", 6 * 20 == 120 and 125 - 120 == 5)
eucl(75, 8, 9, 3, 10)
chk("C : 9 plateaux portent 72 verres, il en reste 3 -> 10 plateaux", 9 * 8 == 72 and 75 - 72 == 3 and -(-75 // 8) == 10)
dec(6, 8, "0.75")
chk("D : vérification 0,75 x 8 = 6", F("0.75") * 8 == 6)
chk("D erreur sens : 8 / 6 = 1,33... non décimal", F(8, 6).denominator == 3)
utilises += [(150, 8), (125, 20), (75, 8), (6, 8)]

print("== S5 : Le détective des divisions ==")
eucl(4872, 8, 609, 0, 10)
chk("ordre de grandeur : 4 800 / 8 = 600 ; 69 x 8 = 552 très loin de 4 872", 4800 // 8 == 600 and 69 * 8 == 552)
dec("75.5", 5, "15.1")
chk("ordre de grandeur : 75 / 5 = 15 ; 1,51 x 5 = 7,55", 75 // 5 == 15 and F("1.51") * 5 == F("7.55"))
dec("63.6", 6, "10.6")
chk("ordre de grandeur : 60 / 6 = 10 ; 10,6 x 6 = 63,6 (juste)", 60 // 6 == 10 and F("10.6") * 6 == F("63.6"))
eucl(5628, 28, 201, 0)
chk("ordre de grandeur : 5 600 / 28 = 200 ; 21 x 28 = 588 très loin de 5 628", 5600 // 28 == 200 and 5600 % 28 == 0 and 21 * 28 == 588)
chk("nombre de chiffres : 8 x 100 = 800 <= 4872 < 8000 ; 28 x 100 = 2800 <= 5628 < 28000",
    800 <= 4872 < 8000 and 2800 <= 5628 < 28000)
chk("bilan : 4 872 / 8 -> quotient à 3 chiffres ; 69 n'en a que 2", len(str(4872 // 8)) == 3)
utilises += [(4872, 8), ("75.5", 5), ("63.6", 6), (5628, 28)]

print("== Valeurs complémentaires (procédures, erreurs, différenciation) ==")
chk("S1 rapides : 7 x 13 = 91 ; 7 x 13 + 6 = 97 (6 < 7)", 7 * 13 == 91 and 7 * 13 + 6 == 97)
chk("S1 essais : 7 x 10 = 70, reste 25 ; 7 x 3 = 21", 95 - 70 == 25 and 7 * 3 == 21)
chk("S2 rapides : 24 x 130 + 23 = 3143, quotient 130", 24 * 130 + 23 == 3143 and divmod(3143, 24) == (130, 23))
chk("S2 essai : 24 x 4 = 96", 24 * 4 == 96)
chk("S3 essais : 1,5 x 4 = 6 ; 1,8 x 4 = 7,2", F("1.5") * 4 == 6 and F("1.8") * 4 == F("7.2"))
chk("S3 rapides : 7 / 8 = 0,875 (pas au centième près)", F(7, 8) == F("0.875"))
chk("S3 : 1 euro + 7 x 0,1 + 5 x 0,01 = 1,75", 1 + 7 * F("0.1") + 5 * F("0.01") == F("1.75"))
eucl(15, 8, 1, 7, 10); eucl(70, 8, 8, 6, 10)
chk("S4 erreurs : 125 / 20 = 6,25 ; 75 / 8 = 9,375 ; 1,5 / 8 = 0,1875",
    F(125, 20) == F("6.25") and F(75, 8) == F("9.375") and F("1.5") / 8 == F("0.1875"))
chk("S4 B : 20, 40, ..., 120 (6 additions)", list(range(20, 121, 20)) == [20, 40, 60, 80, 100, 120])
chk("S4 D : 600 c / 8 = 75 c", 600 / 8 == 75)
chk("S5 : 48 / 8 = 6 ; 56 / 28 = 2", 48 // 8 == 6 and 56 / 28 == 2)
chk("S5 : 609 x 8 = 4872 ; 15,1 x 5 = 75,5 ; 201 x 28 = 5628",
    609 * 8 == 4872 and F("15.1") * 5 == F("75.5") and 201 * 28 == 5628)

print("== Cadre et nombres de l'évaluation ==")
norm = lambda c: (str(F(c[0])), c[1])
eval_norm = {norm(c) for c in NOMBRES_EVAL}
for c in utilises:
    chk(f"{c[0]} / {c[1]} n'est pas une division de l'évaluation", norm(c) not in eval_norm)
chk("aucun diviseur non entier ; diviseurs < 100 (euclidienne), < 10 (décimale)",
    all(isinstance(c[1], int) and 0 < c[1] < 100 for c in utilises))

print()
print("TOUT EST VERIFIE" if ok else "AU MOINS UNE VERIFICATION A ECHOUE")
raise SystemExit(0 if ok else 1)
