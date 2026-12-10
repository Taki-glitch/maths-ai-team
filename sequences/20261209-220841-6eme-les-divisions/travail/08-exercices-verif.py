#!/usr/bin/env python3
"""Vérification des exercices et corrigés (étape 08, agent Exercices).

Mission 20261209-220841-6eme-les-divisions, 6ème, « Les divisions ».
Recalcule chaque réponse de 08-exercices-corriges.md et contrôle le cadre du programme :
- division euclidienne posée : diviseur entier, 1 <= diviseur < 100 ;
- division décimale posée : diviseur entier non nul < 10 ;
- division par 10, 100, 1 000 : automatisme (sans technique posée).
Vérifie aussi qu'aucun calcul de l'évaluation (04-evaluation.md) n'est repris.
Usage : python3 -I 08-exercices-verif.py > 08-exercices-verif.out.txt
"""
from decimal import Decimal as D
from fractions import Fraction as F

ERREURS = []
NB = 0


def ok(cond, msg):
    global NB
    NB += 1
    if not cond:
        ERREURS.append(msg)
        print("  ECHEC :", msg)


def fr(x):
    """Affichage à la française (virgule décimale, espace des milliers)."""
    s = format(D(str(x)).normalize(), "f")
    if "." in s:
        e, d = s.split(".")
    else:
        e, d = s, ""
    neg = e.startswith("-")
    e = e.lstrip("-")
    g = ""
    while len(e) > 3:
        g = " " + e[-3:] + g
        e = e[:-3]
    g = e + g
    return ("-" if neg else "") + g + ("," + d if d else "")


# --------------------------------------------------------------------------
# Nombres de l'évaluation et des autres documents à ne pas reprendre
# --------------------------------------------------------------------------
INTERDITS = {  # (dividende, diviseur)
    (D(247), 9), (D(4215), 7), (D(1958), 23), (D(350), 12), (D(260), 48),
    (D("13.8"), 6), (D("14.40"), 8), (D("5.70"), 3), (D("56.4"), 4),
    (D("87.5"), 7), (D(9), 4),
    # découvertes / cours prévus par le plan
    (D(95), 7), (D(157), 6), (D(3128), 24), (D(6345), 21), (D(7), 4),
    (D("43.2"), 8), (D(9855), 6), (D("986.3"), 5), (D(150), 8), (D(125), 20),
    (D(536), 45), (D(4872), 8), (D("75.5"), 5), (D("63.6"), 6), (D(5628), 28),
    (D(295), 18),
    # exercices du manuel déjà donnés en classe (02-bibliotheque.md)
    (D(783), 9), (D(183), 14), (D(258), 18), (D(3875), 13), (D("4.5"), 3),
    (D(194), 8), (D(166), 3), (D("2.45"), 7), (D("1.9"), 6), (D(1954), 7),
    (D(390), 55),
}
INTERDITS_MENTAL = {D("45.6"), D("7.2"), D(318)}  # Ex. 2 Q1 de l'évaluation

UTILISES = []  # (exercice, dividende, diviseur)


# --------------------------------------------------------------------------
# Divisions posées : calcul, étapes, contrôle du cadre
# --------------------------------------------------------------------------
def etapes_euclide(a, b):
    """Étapes de la division euclidienne posée de l'entier a par l'entier b."""
    chiffres = str(a)
    et = []
    partiel = 0
    q = ""
    commence = False
    for c in chiffres:
        partiel = partiel * 10 + int(c)
        if not commence and partiel < b:
            continue
        commence = True
        k = partiel // b
        et.append(f"{fr(partiel)} : {k} fois {b} ({b} x {k} = {fr(b * k)}), reste {partiel - b * k}")
        q += str(k)
        partiel -= b * k
    if not commence:
        q = "0"
    return int(q), partiel, et


def euclide(ex, a, b, q_att, r_att, posee=True):
    a = int(a)
    ok(isinstance(b, int) and 1 <= b < 100, f"{ex} : diviseur {b} hors cadre (entier < 100)")
    ok((D(a), b) not in INTERDITS, f"{ex} : {a} ÷ {b} déjà utilisé (évaluation, cours ou manuel)")
    q, r = divmod(a, b)
    ok((q, r) == (q_att, r_att), f"{ex} : {a} ÷ {b} donne q={q}, r={r} (attendu {q_att}, {r_att})")
    ok(b * q + r == a and 0 <= r < b, f"{ex} : égalité de contrôle")
    UTILISES.append((ex, D(a), b))
    print(f"[{ex}] {fr(a)} = {b} x {fr(q)} + {r}   (contrôle : {b} x {fr(q)} + {r} = {fr(b * q + r)}, reste {r} < {b})")
    if posee:
        q2, r2, et = etapes_euclide(a, b)
        ok((q2, r2) == (q, r), f"{ex} : étapes incohérentes")
        print(f"      quotient à {len(str(q))} chiffre(s) ; étapes : " + " | ".join(et))
    return q, r


def etapes_decimale(a, b, maxdec=6):
    """Étapes de la division décimale posée de a (Decimal) par l'entier b."""
    s = format(a, "f")
    ent, _, dec = s.partition(".")
    et = []
    partiel = 0
    q = ""
    i = 0
    digits = list(ent) + ["V"] + list(dec)
    commence = False
    pos = 0
    while True:
        if pos < len(digits):
            c = digits[pos]
            pos += 1
        else:
            if partiel == 0 and "," in q:
                break
            if q.count(",") and len(q.split(",")[1]) >= maxdec:
                et.append("... (la division continue)")
                break
            c = "0"
            if "V" not in digits[:pos] and "," not in q:
                c = "V"
            else:
                et.append("on ajoute un zéro")
        if c == "V":
            if not commence:
                q = "0"
                commence = True
            q += ","
            et.append("on abaisse le chiffre des dixièmes : virgule au quotient")
            continue
        partiel = partiel * 10 + int(c)
        if not commence and partiel < b:
            continue
        commence = True
        k = partiel // b
        et.append(f"{partiel} : {k} fois {b}, reste {partiel - b * k}")
        q += str(k)
        partiel -= b * k
        if pos >= len(digits) and partiel == 0:
            break
    return q.rstrip(","), et


def decimale(ex, a, b, q_att, millieme=False):
    a = D(str(a))
    ok(isinstance(b, int) and 1 <= b < 10, f"{ex} : diviseur {b} hors cadre (entier non nul < 10)")
    ok((a, b) not in INTERDITS, f"{ex} : {a} ÷ {b} déjà utilisé (évaluation, cours ou manuel)")
    q = F(a) / b
    exact = (q * (1000 if millieme else 100)).denominator == 1
    ok(q == F(D(str(q_att))), f"{ex} : {a} ÷ {b} = {float(q)} (attendu {q_att})")
    ok(exact, f"{ex} : le quotient {a} ÷ {b} ne s'arrête pas au centième (au millième pour un item Rouge signalé)")
    ok(D(str(q_att)) * b == a, f"{ex} : vérification par multiplication")
    UTILISES.append((ex, a, b))
    qs, et = etapes_decimale(a, b)
    print(f"[{ex}] {fr(a)} ÷ {b} = {fr(q_att)}   (contrôle : {b} x {fr(q_att)} = {fr(D(str(q_att)) * b)})")
    print("      étapes : " + " | ".join(et))
    return D(str(q_att))


def mental(ex, a, p, q_att):
    a = D(str(a))
    ok(p in (10, 100, 1000), f"{ex} : division mentale par {p}")
    ok(a not in INTERDITS_MENTAL, f"{ex} : {a} déjà utilisé dans l'évaluation")
    q = a / p
    ok(q == D(str(q_att)), f"{ex} : {a} ÷ {p} = {q} (attendu {q_att})")
    print(f"[{ex}] {fr(a)} ÷ {fr(p)} = {fr(q_att)}")


def titre(t):
    print()
    print("=" * 78)
    print(t)
    print("=" * 78)


# ==========================================================================
titre("SEANCE 1 : sens de la division euclidienne, vocabulaire (diviseur < 10)")
# Vert
euclide("S1-V1", 68, 5, 13, 3, posee=False)
print("      multiples de 6 :", [6 * k for k in range(1, 11)])
euclide("S1-V2a", 45, 6, 7, 3, posee=False)
euclide("S1-V2b", 52, 6, 8, 4, posee=False)
euclide("S1-V2c", 60, 6, 10, 0, posee=False)
print("      multiples de 8 :", [8 * k for k in range(1, 9)])
euclide("S1-V3", 59, 8, 7, 3, posee=False)
# Bleu
euclide("S1-B1", 314, 6, 52, 2)
euclide("S1-B2a", 529, 8, 66, 1)
euclide("S1-B2b", 706, 7, 100, 6)
euclide("S1-B2c", 1263, 4, 315, 3)
euclide("S1-B3", 134, 9, 14, 8)
euclide("S1-B4", 220, 6, 36, 4)
# Rouge
sol = [n for n in range(0, 200) if n // 4 == 13]
ok(sol == [52, 53, 54, 55], "S1-R1 : dividendes de quotient 13 par 4")
print(f"[S1-R1] dividendes donnant un quotient 13 par 4 : {sol}")
for ex, a, b, q, r, juste in [("S1-R2a", 75, 8, 8, 11, False), ("S1-R2b", 100, 7, 13, 9, False),
                              ("S1-R2c", 61, 9, 6, 7, True)]:
    ok(b * q + r == a, f"{ex} : l'égalité proposée doit être vraie en calcul")
    ok((r < b) == juste, f"{ex} : statut de l'égalité")
    ok(b < 10, f"{ex} : diviseur < 10")
    qq, rr = divmod(a, b)
    print(f"[{ex}] {a} = {b} x {q} + {r} : calcul juste ; reste {r} {'<' if r < b else '>='} {b}"
          f" -> {'division euclidienne correcte' if juste else f'à corriger : {a} = {b} x {qq} + {rr}'}")
    UTILISES.append((ex, D(a), b))
ok(7 * 15 + 6 == 111 and 111 // 7 == 15 and 111 % 7 == 6, "S1-R3")
print("[S1-R3] diviseur 7, quotient 15, plus grand reste 6 : dividende 7 x 15 + 6 = 111")
# Maison
euclide("S1-M1", 467, 5, 93, 2)
euclide("S1-M2", 85, 9, 9, 4, posee=False)

# ==========================================================================
titre("SEANCE 2 : division euclidienne posée, diviseur entier < 100")
print("      multiples de 13 :", [13 * k for k in range(1, 10)])
euclide("S2-V1", 851, 13, 65, 6)
print("      multiples de 25 :", [25 * k for k in range(1, 10)])
euclide("S2-V2", 1538, 25, 61, 13)
print("      multiples de 21 :", [21 * k for k in range(1, 10)])
euclide("S2-V3", 2140, 21, 101, 19)
print("      multiples de 36 :", [36 * k for k in range(1, 10)])
euclide("S2-B1", 2047, 36, 56, 31)
print("      multiples de 17 :", [17 * k for k in range(1, 10)])
euclide("S2-B2", 918, 17, 54, 0)
euclide("S2-B3", 5730, 56, 102, 18)
ok(5600 // 56 == 100, "S2-B3 ordre de grandeur")
print("      ordre de grandeur S2-B3 : 5 600 ÷ 56 = 100, quotient à 3 chiffres")
euclide("S2-B4", 3253, 16, 203, 5)
ok(3200 // 16 == 200, "S2-B4 ordre de grandeur")
# Rouge
cands = []
for d in range(10):
    a = 1804 + 10 * d
    for u in range(10):
        q = 50 + u
        if 34 * q + 12 == a:
            cands.append((a, q))
ok(cands == [(1814, 53)], f"S2-R1 : solution unique attendue, trouvé {cands}")
print(f"[S2-R1] 1 8 ? 4 = 34 x 5 ? + 12 : solutions {cands}")
euclide("S2-R1", 1814, 34, 53, 12)
euclide("S2-R2", 6573, 32, 205, 13)
ok(32 * 25 + 13 == 813, "S2-R2 copie fausse")
print("      copie fausse : 32 x 25 + 13 = 813, loin de 6 573 ; ordre de grandeur 6 400 ÷ 32 = 200")
ok(all((45 * q + 44 + 1) % 45 == 0 for q in range(0, 1000)), "S2-R3")
print("[S2-R3] pour tout quotient q, (45 x q + 44) + 1 = 45 x (q + 1) : reste 0 ; exemple 89 = 45 x 1 + 44, 90 = 45 x 2 + 0")
euclide("S2-R3ex", 89, 45, 1, 44, posee=False)
euclide("S2-R3ex2", 90, 45, 2, 0, posee=False)
euclide("S2-M1", 4593, 45, 102, 3)
euclide("S2-M2", 1729, 62, 27, 55)

# ==========================================================================
titre("SEANCE 3 : division décimale, diviseur entier non nul < 10")
decimale("S3-V1", "31.5", 7, "4.5")
decimale("S3-V2", 23, 4, "5.75")
decimale("S3-V3", "8.52", 3, "2.84")
decimale("S3-B1a", "92.4", 6, "15.4")
decimale("S3-B1b", 51, 4, "12.75")
decimale("S3-B1c", "106.2", 9, "11.8")
decimale("S3-B1d", "7.35", 5, "1.47")
decimale("S3-B1e", "2.64", 8, "0.33")
for ex, a, b, q, juste in [("S3-B2a", "34.2", 6, "5.7", True), ("S3-B2b", 18, 5, "3.6", True),
                           ("S3-B2c", "41.4", 9, "4.06", False)]:
    prod = D(q) * b
    ok((prod == D(str(a))) == juste, f"{ex} : statut")
    print(f"[{ex}] {b} x {fr(q)} = {fr(prod)} -> {'juste' if juste else 'faux'}")
decimale("S3-B2a", "34.2", 6, "5.7")
decimale("S3-B2b", 18, 5, "3.6")
decimale("S3-B2c", "41.4", 9, "4.6")
# Rouge
qs, et = etapes_decimale(D(10), 3, maxdec=4)
ok(qs.startswith("3,333"), "S3-R1a 10 ÷ 3")
print(f"[S3-R1a] 10 ÷ 3 = {qs}... : " + " | ".join(et) + "  (reste 1 qui revient : ne s'arrête pas)")
ok(F(10, 3) * 1000 % 1 != 0, "S3-R1a non décimal")
ok(all((10 * 10 ** k) % 3 == 1 for k in range(10)), "S3-R1a reste toujours 1")
qs, et = etapes_decimale(D(25), 6, maxdec=4)
ok(qs.startswith("4,1666"), "S3-R1b 25 ÷ 6")
print(f"[S3-R1b] 25 ÷ 6 = {qs}... : " + " | ".join(et) + "  (reste 4 qui revient)")
UTILISES += [("S3-R1a", D(10), 3), ("S3-R1b", D(25), 6)]
ok(D("2.35") * 7 == D("16.45"), "S3-R2a")
decimale("S3-R2a", "16.45", 7, "2.35")
ok(D("0.45") * 8 == D("3.6"), "S3-R2b")
decimale("S3-R2b", "3.6", 8, "0.45")
arr = []
for b in range(1, 10):
    q = F(1, b)
    stop = any((q * 10 ** k).denominator == 1 for k in range(0, 10))
    if stop:
        arr.append((b, q))
ok([b for b, _ in arr] == [1, 2, 4, 5, 8], "S3-R3")
print("[S3-R3] 1 ÷ b s'arrête pour b = " + ", ".join(f"{b} (1 ÷ {b} = {fr(D(q.numerator) / q.denominator)})" for b, q in arr)
      + " ; ne s'arrête pas pour 3, 6, 7, 9")
UTILISES += [("S3-R3", D(1), b) for b in range(1, 10)]
decimale("S3-M1a", "74.4", 8, "9.3")
decimale("S3-M1b", 27, 6, "4.5")

# ==========================================================================
titre("SEANCE 4 : problèmes de division")
decimale("S4-V1", "8.5", 5, "1.7")
euclide("S4-V2", 70, 6, 11, 4, posee=False)
euclide("S4-V3", 52, 8, 6, 4, posee=False)
ok(6 * 8 == 48 and 52 - 48 == 4, "S4-V3 personnes debout")
print("      S4-V3 : 6 tables -> 48 places, 4 personnes debout, donc 7 tables")
decimale("S4-B1", "18.8", 4, "4.7")
euclide("S4-B2", 618, 26, 23, 20)
print("      S4-B2 : 23 rangées complètes, 20 spectateurs restants -> 24 rangées")
euclide("S4-B3", 1000, 34, 29, 14)
p6 = decimale("S4-B4a", "9.3", 6, "1.55")
p4 = decimale("S4-B4b", "6.4", 4, "1.6")
ok(p6 < p4, "S4-B4 pack de 6 moins cher")
print(f"      S4-B4 : 1,55 € < 1,60 € : pack de 6 plus avantageux ; erreur fréquente 9,30 > 6,40")
a = decimale("S4-R1a", "3.4", 4, "0.85")
b = decimale("S4-R1b", "4.98", 6, "0.83")
c = decimale("S4-R1c", "7.56", 9, "0.84")
ok(b < c < a, "S4-R1 classement")
print("      S4-R1 : 0,83 < 0,84 < 0,85 : lot de 6 le plus avantageux")
euclide("S4-R2a", 1000, 8, 125, 0)
euclide("S4-R2b", 125, 60, 2, 5, posee=False)
print("      S4-R2 : 1 000 pages en 125 min = 2 h 5 min")
sol = [n for n in range(11, 100) if n % 4 == 1 and n % 5 == 1 and n % 6 == 1]
ok(sol == [61], f"S4-R3 : {sol}")
print(f"[S4-R3] nombres entre 11 et 99 avec reste 1 par 4, par 5 et par 6 : {sol}")
for b in (4, 5, 6):
    euclide(f"S4-R3/{b}", 61, b, 61 // b, 1, posee=False)
decimale("S4-M1", "6.3", 7, "0.9")
euclide("S4-M2", 478, 9, 53, 1)
print("      S4-M2 : 53 minibus pleins, 1 supporter restant -> 54 minibus")

# ==========================================================================
titre("SEANCE 5 : ordre de grandeur et révision")
euclide("S5-V1a", 3588, 6, 598, 0, posee=False)
ok(3600 // 6 == 600, "S5-V1a og")
decimale("S5-V1b", "41.6", 8, "5.2")
ok(40 // 8 == 5, "S5-V1b og")
euclide("S5-V1c", 2893, 31, 93, 10, posee=False)
ok(3000 // 30 == 100 and 2700 // 30 == 90, "S5-V1c og")
print("      ordres de grandeur : 3 600 ÷ 6 = 600 ; 40 ÷ 8 = 5 ; 2 700 ÷ 30 = 90 (ou 3 000 ÷ 30 = 100)")
euclide("S5-V2a", 5642, 7, 806, 0)
ok(5600 // 7 == 800, "S5-V2a og")
decimale("S5-V2b", "27.6", 4, "6.9")
ok(28 // 4 == 7, "S5-V2b og")
decimale("S5-V2c", "48.5", 5, "9.7")
ok(50 // 5 == 10, "S5-V2c og")
euclide("S5-V3a", 1337, 9, 148, 5, posee=False)
euclide("S5-V3b", 694, 5, 138, 4)
print("      multiples de 30 :", [30 * k for k in range(1, 9)])
euclide("S5-V4", 230, 30, 7, 20, posee=False)
# Bleu (structure de l'évaluation)
euclide("S5-B1a", 7304, 52, 140, 24, posee=False)
euclide("S5-B1b", 6323, 9, 702, 5)
euclide("S5-B1c", 2683, 38, 70, 23)
mental("S5-B2a", "63.9", 10, "6.39")
mental("S5-B2a", "4.5", 100, "0.045")
mental("S5-B2a", 2075, 1000, "2.075")
decimale("S5-B2b", "104.5", 5, "20.9")
decimale("S5-B2b", 33, 4, "8.25")
decimale("S5-B2c", "91.8", 6, "15.3")
ok(90 // 6 == 15 and D("1.53") * 6 == D("9.18"), "S5-B2c og")
print("      S5-B2c : 90 ÷ 6 = 15 ; 6 x 1,53 = 9,18 et non 91,8")
euclide("S5-B3a", 425, 15, 28, 5)
euclide("S5-B3b", 317, 52, 6, 5)
print("      S5-B3b : 6 navettes pleines, 5 personnes restantes -> 7 navettes")
decimale("S5-B4a", "16.2", 9, "1.8")
l5 = decimale("S5-B4b", "8.75", 5, "1.75")
l2 = decimale("S5-B4b", "3.6", 2, "1.8")
ok(l5 < l2, "S5-B4b")
# Rouge
for a, q in [("147.6", "24.6"), ("14.76", "2.46"), ("1.476", "0.246")]:
    decimale("S5-R1", a, 6, q, millieme=True)
euclide("S5-R1ref", 1476, 6, 246, 0, posee=False)
euclide("S5-R2a", 8050, 23, 350, 0)
euclide("S5-R2b", 1610, 23, 70, 0)
mini = min(n for n in range(1, 10000) if len(str(n // 47)) == 3 and n // 47 >= 100)
ok(mini == 4700, f"S5-R2c : {mini}")
print(f"[S5-R2c] plus petit entier dont le quotient par 47 a 3 chiffres : {mini} (= 47 x 100)")
sol = [n for n in range(0, 400) if n // 8 == 25]
sol5 = [n for n in sol if n % 5 == 0]
ok(sol == list(range(200, 208)) and sol5 == [200, 205], "S5-R3")
print(f"[S5-R3] dividendes de quotient 25 par 8 : {sol} ; divisibles par 5 : {sol5}")
euclide("S5-M1", 7128, 24, 297, 0)
ok(7000 // 24 >= 100, "S5-M1 og")
print("      S5-M1 : ordre de grandeur 7 200 ÷ 24 = 300, quotient à 3 chiffres")

# ==========================================================================
titre("VALEURS CITEES DANS LES RELANCES ET LES REPERES DU CORRIGE")
ok(len([n for n in range(200) if n // 9 == 13]) == 9, "S1-R1 relance diviseur 9")
ok(112 == 7 * 16, "S1-R3 relance")
u = [q for q in range(50, 60) if (34 * q) % 10 == 2]
ok(u == [53, 58] and 34 * 58 + 12 == 1984 and 34 * 53 == 1802, "S2-R1 relance")
print(f"[S2-R1 relance] quotients 5? avec 34 x q terminé par 2 : {u} ; 34 x 58 + 12 = {34 * 58 + 12}")
ok(45 * 10 + 44 == 494 and 495 % 45 == 0, "S2-R3 relance")
ok(all((45 * q + 43 + 1) % 45 == 44 for q in range(100)), "S2-R3 relance reste 43")
ok(5600 <= 5730 < 56000, "S2-B3 encadrement")
ok(16 * 203 == 3248 and 21 * 11 == 231 and 21 * 101 == 2121, "S2 produits cités")
ok(13 * 65 == 845 and 25 * 61 == 1525 and 45 * 102 == 4590 and 62 * 27 == 1674, "S2 produits cités (2)")
ok(round(108 / 9) == 12 and 9 * D("4.06") == D("36.54"), "S3 repères")
ok([d for d in range(1, 10) if F(1, d).denominator in (1, 2, 4, 5, 8)] == [1, 2, 4, 5, 8], "S3-R3")
ok(str(F(1, 7) * 10 ** 6 // 1) == "142857", "S3-R3 1/7")
ok(26 * 23 == 598 and 4 * D("4.7") == D("18.8"), "S4-B1/B2 produits")
ok([n for n in range(1, 100) if n % 60 == 0] == [60], "S4-R3 multiples communs de 4, 5, 6")
ok(D("18.80") * 4 == D("75.20"), "S4-B1 erreur fréquente")
ok(52 * 6 == 312 and 6 * 8 == 48, "S5/S4 produits cités")
ok(2800 // 40 == 70 and 100 // 5 == 20 and 7200 // 24 == 300, "S5 repères")
ok(47 * 99 + 46 == 4699 and 4699 // 47 == 99, "S5-R2 b")
ok(2300 <= 8050 < 23000 and 230 <= 1610 < 2300, "S5-R2 a encadrements")
ok(2 < D("14.76") / 6 < 3 and D("1.476") / 6 < 1 and round(150 / 6) == 25, "S5-R1 ordres de grandeur")
ok(38 * 70 == 2660 and 210 + 20 == 230, "S5 produits cités")
print("Relances et repères : vérifiés")

# ==========================================================================
titre("CONTROLES GLOBAUX")
dejavu = {}
for ex, a, b in UTILISES:
    dejavu.setdefault((a, b), []).append(ex)
doublons = {k: v for k, v in dejavu.items() if len({e.split('-')[0] + e.split('-')[1][:2] for e in v}) > 1
            and not all(e.startswith("S3-R3") for e in v)}
print("Divisions présentes dans plusieurs exercices :",
      {f"{fr(a)} ÷ {b}": v for (a, b), v in doublons.items()} or "aucune")
print(f"Nombre de divisions contrôlées : {len(UTILISES)}")
print(f"Diviseurs des divisions euclidiennes et décimales : {sorted({b for _, _, b in UTILISES})}")
ok(all(b < 100 for _, _, b in UTILISES), "aucun diviseur >= 100")
print(f"Nombre de vérifications : {NB}")
print()
if ERREURS:
    print(f"ECHECS : {len(ERREURS)}")
    for e in ERREURS:
        print(" -", e)
    raise SystemExit(1)
print("TOUT EST VERIFIE")
