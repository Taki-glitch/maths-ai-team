"""Vérification des données numériques proposées dans 05-plan-sequence.md."""
from fractions import Fraction as F

ok = True
def chk(label, cond):
    global ok
    print(("OK   " if cond else "ECHEC"), label)
    ok = ok and cond

def eucl(a, b, q, r, maxdiv=100):
    chk(f"{a} = {b} x {q} + {r} (diviseur entier < {maxdiv}, reste < diviseur)",
        a == b*q + r and 0 <= r < b and 0 < b < maxdiv)

def dec(a, b, q):
    a, q = F(a), F(q)
    chk(f"{a} / {b} = {q} exact (diviseur entier non nul < 10)",
        a / b == q and 0 < b < 10)

# S1
eucl(95, 7, 13, 4, 10); eucl(157, 6, 26, 1, 10); eucl(53, 4, 13, 1, 10)
# S2
eucl(6345, 21, 302, 3); eucl(3128, 24, 130, 8); eucl(2047, 36, 56, 31); eucl(918, 17, 54, 0)
chk("multiples de 24 : 24..216", [24*k for k in range(1,10)] == [24,48,72,96,120,144,168,192,216])
# S3
dec("9855", 6, "1642.5"); dec("986.3", 5, "197.26"); dec("7", 4, "1.75"); dec("43.2", 8, "5.4")
chk("10/3 non décimal (dénominateur réduit contient 3)", F(10,3).denominator == 3)
chk("73/6 non décimal", F(73,6).denominator == 6)
# S4
dec("150", 8, "18.75")   # 1,5 L = 150 cL dans 8 verres
dec("15.60", 3, "5.2")   # 15,60 EUR a 3 EUR le metre
eucl(125, 20, 6, 5)      # 1,25 L = 125 cL, verres de 20 cL
eucl(536, 45, 11, 41); chk("bus : 12 bus nécessaires", -(-536 // 45) == 12)
chk("roses : 295 = 16 x 18 + 7", 295 == 16*18 + 7)
# S5
eucl(4872, 8, 609, 0, 10); dec("63.6", 6, "10.6"); dec("75.5", 5, "15.1")
chk("ordre de grandeur 75,5/5 ~ 15 (76/5 = 15,2)", abs(F("75.5")/5 - 15) < 1)
eucl(5628, 28, 201, 0)
print("TOUT EST VERIFIE" if ok else "ERREURS")
