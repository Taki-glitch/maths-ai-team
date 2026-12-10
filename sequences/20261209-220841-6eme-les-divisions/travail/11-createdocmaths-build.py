#!/usr/bin/env python3
"""Construit 11-createdocmaths.json à partir des productions de la mission (lecture seule)."""
import json
import re
import sys
from pathlib import Path

W = Path(sys.argv[1])
OUT = W / "11-createdocmaths.json"


def read(name):
    return (W / name).read_text(encoding="utf-8")


def clean(md):
    """Retire les blocs de style pandoc, les commentaires HTML ; niveaux de titres décalés."""
    md = re.sub(r"<!--.*?-->", "", md, flags=re.S)
    md = re.sub(r'\[([^\]]*)\]\{custom-style="[^"]*"\}', r"\1", md)
    lines = []
    for l in md.split("\n"):
        if l.startswith(":::"):
            continue
        if l.startswith("# "):
            l = "## " + l[2:]
        elif l.startswith("## "):
            l = "### " + l[3:]
        lines.append(l)
    out = "\n".join(lines)
    out = re.sub(r"\n{3,}", "\n\n", out)
    return out.strip()


def section(md, start, end=None):
    i = md.index(start)
    j = md.index(end, i + len(start)) if end else len(md)
    return md[i:j]


dec = read("06-decouverte.md")
cours = read("07-cours.md")
exo = read("08-exercices.md")
ev = read("04-evaluation.md")

dec_heads = ["# Séance 1 : Les roses", "# Séance 2 : Les cartes postales", "# Séance 3 : Partager 7 €",
             "# Séance 4 : Le jus d'orange", "# Séance 5 : Le détective des divisions", "# Auto-contrôle"]
exo_heads = ["# Séance 1 :", "# Séance 2 :", "# Séance 3 :", "# Séance 4 :", "# Séance 5 :", None]


def activite(n):
    s = section(dec, dec_heads[n - 1], dec_heads[n])
    s = "\n".join(l for l in s.split("\n")[1:] if not l.startswith("**Pistes envisagées.**"))
    return clean(s)


def pistes(n):
    s = section(dec, dec_heads[n - 1], dec_heads[n])
    for l in s.split("\n"):
        if l.startswith("**Pistes envisagées.**"):
            return l.replace("**Pistes envisagées.**", "").strip()
    return ""


def exos(n):
    s = section(exo, exo_heads[n - 1], exo_heads[n]) if exo_heads[n] else section(exo, exo_heads[n - 1])
    k = s.index("## À la maison")
    classe = "\n".join(s[:k].split("\n")[1:])
    maison = "\n".join(s[k:].split("\n")[1:])
    return clean(classe), clean(maison)


cours_heads = ["# I. ", "# II. ", "# Partie 2", "# IV. ", "# V. "]
c1 = section(cours, "# Partie 1", "# II. ")
c2 = section(cours, "# II. ", "# Partie 2")
c3 = section(cours, "# Partie 2", "# IV. ")
c4 = section(cours, "# IV. ", "# V. ")
c5 = section(cours, "# V. ")
traces = [clean(c) for c in (c1, c2, c3, c4, c5)]

BOREF = ("Programme de mathématiques pour le cycle 3, classe de 6ème : Nombres et calculs, "
         "les nombres entiers et décimaux, PDF p. 13-14 (BOENJS du 17 avril 2025)")
BO = ("- Deux sens de la division : partition (valeur d'une part) et quotition (nombre de parts égales)\n"
      "- Technique posée de la division euclidienne et de la division décimale dans les cas simples du programme ; au-delà, calculatrice\n"
      "- Automatismes : diviser un décimal par 1, 10, 100, 1 000 ; $\\frac{1}{10} = 0{,}1$ ; $\\frac{1}{100} = 0{,}01$ ; $\\frac{1}{1000} = 0{,}001$")
CAPA = ("- Effectuer la division euclidienne d'un nombre entier par un nombre entier inférieur à 100\n"
        "- Résoudre des problèmes mettant en jeu des divisions euclidiennes\n"
        "- Diviser un nombre décimal par un nombre entier non nul inférieur à 10\n"
        "- Résoudre des problèmes mettant en jeu des divisions décimales\n"
        "- Contrôler les résultats à l'aide d'ordres de grandeur")
CADRE = """## Volume horaire
6 séances de 55 min : 5 séances d'apprentissage et 1 séance d'évaluation (séance 6, à valider par le professeur). Durée de 55 min et dates : à confirmer.

## Domaine et thème
Nombres et calculs : les nombres entiers et décimaux (6ème, cycle 3). Programme de mathématiques pour le cycle 3, PDF p. 13-14 (BOENJS du 17 avril 2025).

## Problématique
Comment partager ou faire des groupes égaux, trouver un quotient exact ou un quotient et un reste, et contrôler son résultat sans calculatrice ?

## Objectifs généraux
- Reconnaître une division (partition : valeur d'une part ; quotition : nombre de parts).
- Nommer dividende, diviseur, quotient, reste ; vérifier : dividende = diviseur × quotient + reste, avec reste < diviseur.
- Poser une division euclidienne par un nombre entier inférieur à 100 (sans oublier de zéro au quotient).
- Diviser un nombre entier ou décimal par un nombre entier non nul inférieur à 10 (virgule au quotient).
- Choisir entre division euclidienne et décimale, interpréter le reste, rédiger une phrase-réponse avec l'unité.
- Contrôler un quotient par un ordre de grandeur ; diviser mentalement par 10, 100, 1 000.

## Progression
1. Séance 1 : sens de la division euclidienne et vocabulaire (diviseur inférieur à 10, réactivation CM1).
2. Séance 2 : technique posée de la division euclidienne, diviseur entier inférieur à 100.
3. Séance 3 : division décimale d'un entier ou d'un décimal par un entier non nul inférieur à 10.
4. Séance 4 : résoudre des problèmes de division (partage ou groupement ; euclidienne ou décimale).
5. Séance 5 : contrôler un quotient par un ordre de grandeur ; bilan et révision.
6. Séance 6 : évaluation sommative (50 min de passation, 4 exercices + bonus, Communiquer sur 2 points).

Structure de chaque séance d'apprentissage : questions flash (8 min) → activité de découverte → trace écrite → entraînement Vert / Bleu / Rouge → bilan et travail à la maison."""
RECO = """- Questions flash : uniquement des notions du cours moyen (tables, division par 10, 100, 1 000, division mentale à diviseur à un chiffre).
- Calculatrice non autorisée en technique ; pas d'usage quotidien en cycle 3.
- Hors programme 6ème : diviseur décimal ; division euclidienne avec un diviseur supérieur ou égal à 100 ; division décimale posée par un entier supérieur ou égal à 10 ; PGCD ; critères de divisibilité autres que par 2, 5, 10.
- Erreurs fréquentes à travailler explicitement : zéro oublié au quotient (S2, S5), reste supérieur ou égal au diviseur (S1, S2), confusion quotient / reste (S1, S4), virgule mal placée (S3, S5), division dans le mauvais sens (S4).
- Contrôle systématique : ordre de grandeur avant, vérification par la multiplication après.
- Divisions qui ne s'arrêtent pas ($10 \\div 3$) et lien fraction-quotient : simple constat (Remarque du cours, parcours Rouge), non évalués.
- Vocabulaire dividende / diviseur / quotient / reste : document « Exemples de réussite » 6e (2025)."""

flash = {
    1: ("Diaporama « Questions Flash — Tables et partages »", "Ardoise, Q1 à l'oral",
        "$7 \\times 8$ ; combien de fois 6 dans 42 ; $72 \\div 9$ ; $52{,}3 \\div 10$ ; $38 = 5 \\times \\ldots + \\ldots$ ; 30 bonbons pour 4",
        "Réactive les tables et la division euclidienne à diviseur à un chiffre (CM1) avant la découverte « Roses »"),
    2: ("Diaporama « Questions Flash — Multiples et divisibilité »", "Ardoise, Q1 à l'oral",
        "$24 \\times 4$ ; $24 \\times 9$ ; divisibilité par 2, 5, 10 ; $184 \\div 8$ ; $132 \\div 4$ ; $45 = 6 \\times \\ldots + \\ldots$",
        "Prépare la table des multiples de 24 et le geste « combien de fois … dans … ? »"),
    3: ("Diaporama « Questions Flash — Dixièmes et centièmes »", "Ardoise, Q1 à l'oral ; rappel écrit en marge",
        "$\\frac{1}{100}$ ; $8{,}3 \\div 100$ ; $615 \\div 1\\,000$ ; $4{,}8 \\div 4$ ; $9{,}6 \\div 3$ ; $5 \\div 2$",
        "Automatismes p. 13 ; transformer un reste en dixièmes avant « Partager 7 € »"),
    4: ("Diaporama « Questions Flash — Partages et conversions »", "Ardoise, Q1 et Q6 à l'oral",
        "$54 \\div 6$ ; $47 = 6 \\times \\ldots + \\ldots$ ; 130 min ; 175 cL ; 29 élèves, tables de 4 ; 13 € pour 2",
        "Conversion de durée et de contenance ; reste à interpréter ; réponse entière ou exacte"),
    5: ("Diaporama « Questions Flash — Ordres de grandeur »", "Ardoise, Q1 à l'oral, Q3 Vrai/Faux justifié ; rappel écrit",
        "$72 \\div 8$ ; $3\\,400 \\div 1\\,000$ ; $27 \\div 1\\,000$ ; 487 entre deux centaines ; $6 \\times 49$ ; $3\\,000 \\div 6$",
        "Arrondir et calculer mentalement pour contrôler un quotient"),
}


def ph(duree, nom, contenu, comment, mode, support, modalites):
    return {"duree": str(duree), "nom": nom, "contenu": contenu, "comment": comment,
            "mode": mode, "support": support, "modalites": modalites}


def flash_phase(n):
    sup, mod, cont, com = flash[n]
    return ph(8, "Questions flash", cont, com, "a", sup, mod)


# Données par séance (reprises de 05-plan-sequence.md, 06, 07, 08, 08-corriges, 09)
S = {}
S[1] = dict(
    nom="Sens de la division euclidienne et vocabulaire",
    objectifs="- Reconnaître qu'un problème de partage (partition) ou de groupement (quotition) relève d'une division.\n- Nommer dividende, diviseur, quotient, reste.\n- Écrire l'égalité dividende = diviseur × quotient + reste et vérifier que le reste est inférieur au diviseur.",
    prereq="- Tables de multiplication.\n- CM1 : division euclidienne posée avec un diviseur à un chiffre.",
    comp=["Chercher", "Modéliser", "Représenter", "Communiquer"],
    compTexte="- **Chercher** : procédures personnelles (soustractions itérées, multiples de 7) pour les roses.\n- **Modéliser** : reconnaître une division dans un problème de groupement ou de partage.\n- **Représenter** : schéma de groupements, schéma de partage, barre.\n- **Communiquer** : vocabulaire dividende, diviseur, quotient, reste ; phrase-réponse.",
    difficultes="- Reste supérieur ou égal au diviseur (12 bouquets, reste 11).\n- Confusion entre nombre de parts et valeur d'une part (« 7 roses par vase »).\n- Confusion quotient / reste dans la réponse.\n- Égalité mal écrite en chaîne ($95 = 7 \\times 13 = 91 + 4$).",
    dec=15, trace=10, entr=17,
    dec_mod="Lecture collective (2 min), recherche individuelle (6 min), binômes (2 min), mise en commun (4 min), question bilan (1 min)",
    dec_com="Coups de pouce : schéma ; bande des multiples de 7. Mise en commun : « 95 = 7 × 13 + 4, et le reste 4 est plus petit que 7 ».",
    trace_cont="Définitions (deux sens de la division ; division euclidienne et vocabulaire), propriété admise (égalité, reste < diviseur), exemple $157 = 6 \\times 26 + 1$, méthode de vérification, erreur fréquente, remarque (multiple, diviseur, divisible).",
    bilan="Questions orales : « Dans $157 = 6 \\times 26 + 1$, qui est le diviseur ? Peut-on avoir un reste de 6 ? ». Consigne du travail à la maison (M1, M2).",
    objFin="L'élève sait nommer les quatre termes d'une division euclidienne, écrire l'égalité de contrôle avec reste < diviseur, et reconnaître un partage ou un groupement.",
    tice="Diaporama de questions flash. Calculatrice non autorisée.",
    entr_list="Vert V1-V3 / Bleu B1-B4 / Rouge R1-R3 (17 min)",
    supp="Rouge R3 ; manuel n° 41 (déjà distribué, non repris)",
    aides="- Bande des multiples de 6 et de 8.\n- « Le dividende est seul de l'autre côté du signe = ».\n- Relance R1 : « plus petit et plus grand reste ? ».\n- Coups de pouce de la découverte : schéma ; bande des multiples de 7.",
    choixTravail="Mémoriser le vocabulaire et l'égalité de contrôle (fixés en classe) ; entretenir la technique posée à diviseur inférieur à 10 (CM1) ; préparer la séance 2, qui reprend la même technique avec un diviseur plus grand.",
    activiteTitre="Activité 1 — Les roses",
    evalBilan="Question bilan de la découverte : « Dans l'égalité, quel nombre est ce qu'on partage, en combien on partage, le résultat, ce qui reste ? Le reste peut-il être égal à 7 ? ». Bilan oral : identifier le diviseur dans $157 = 6 \\times 26 + 1$ ; un reste de 6 est impossible dans la division par 6.",
)
S[2] = dict(
    nom="Poser une division euclidienne (diviseur entier inférieur à 100)",
    objectifs="- Poser et effectuer la division euclidienne d'un entier par un entier inférieur à 100 à l'aide de la table des multiples du diviseur.\n- Prévoir le nombre de chiffres du quotient et ne pas oublier de zéro au quotient.\n- Vérifier le résultat.",
    prereq="- Séance 1 : vocabulaire, égalité de contrôle, reste < diviseur.\n- Tables de multiplication ; multiplier un nombre à deux chiffres par un chiffre.",
    comp=["Calculer", "Raisonner"],
    compTexte="- **Calculer** : technique posée avec la table des multiples du diviseur.\n- **Raisonner** : prévoir le nombre de chiffres du quotient ; vérifier par l'égalité ; repérer un zéro oublié.",
    difficultes="- Zéro oublié au quotient (13 au lieu de 130).\n- Commencer par « 24 dans 3 » ou mal découper le dividende.\n- Reste partiel supérieur au diviseur (mauvais choix dans la table).\n- Table des multiples fausse (retenue).",
    dec=13, trace=12, entr=17,
    dec_mod="Lecture (1 min), Q1-Q2 individuelles (4 min), Q3 individuelle, première étape collective si besoin (4 min), Q4-Q5 (2 min), mise en commun et bilan (2 min)",
    dec_com="Coups de pouce : 24 × 5 = 24 × 10 ÷ 2 ; « commence par 31 » ; « écris 0 au quotient ». Résultat : $3\\,128 = 24 \\times 130 + 8$.",
    trace_cont="Méthode (table des multiples, premier dividende partiel, nombre de chiffres du quotient, abaisser, zéro au quotient, vérifier), exemple $6\\,345 = 21 \\times 302 + 3$, erreur fréquente du zéro oublié.",
    bilan="« Combien de chiffres aura le quotient de $6\\,345 \\div 21$ ? Pourquoi ? ». Consigne du travail à la maison (M1, M2).",
    objFin="L'élève sait poser une division euclidienne par un entier inférieur à 100, prévoir le nombre de chiffres du quotient, écrire les zéros au quotient et vérifier.",
    tice="Diaporama de questions flash. Calculatrice non autorisée.",
    entr_list="Vert V1-V3 / Bleu B1-B4 / Rouge R1-R3 (17 min)",
    supp="Rouge R3",
    aides="- Tables des multiples de 13, 25, 21 fournies.\n- Nombre de chiffres du quotient donné.\n- Carte « on écrit 0 au quotient ».\n- Relance R1 : chiffre des unités.\n- Découverte : table des multiples de 24 fournie, potence pré-tracée avec trois cases au quotient.",
    choixTravail="Entretien de la technique (une division avec zéro au quotient, une avec un grand reste) ; la vérification par l'égalité permet à l'élève de s'autocorriger à la maison.",
    activiteTitre="Activité 2 — Les cartes postales",
    evalBilan="Question bilan : « Combien de chiffres a le quotient ? Comment pouvait-on le prévoir ? Que se passe-t-il quand 24 ne va pas dans le nombre ? ». Bilan oral : le quotient de $6\\,345 \\div 21$ a 3 chiffres (premier dividende partiel 63, chiffre des centaines).",
)
S[3] = dict(
    nom="Division décimale par un entier non nul inférieur à 10",
    objectifs="- Diviser un entier ou un décimal par un entier non nul inférieur à 10 en plaçant la virgule au quotient au moment où l'on abaisse le chiffre des dixièmes.\n- Prolonger la division d'un entier au-delà de la virgule ($9 = 9{,}00$).\n- Vérifier par la multiplication.",
    prereq="- CM2 : division décimale avec dividende entier ou décimal et diviseur à un chiffre.\n- Numération décimale (dixièmes, centièmes) ; $\\frac{1}{10} = 0{,}1$ ; $\\frac{1}{100} = 0{,}01$.\n- Séances 1 et 2 : division euclidienne posée.",
    comp=["Calculer", "Raisonner", "Chercher"],
    compTexte="- **Calculer** : division décimale posée, virgule au quotient, zéros ajoutés au dividende.\n- **Raisonner** : vérification $(a \\div b) \\times b = a$ ; ordre de grandeur pour placer la virgule.\n- **Chercher** : partager 7 € au centime près ; parcours Rouge (divisions qui ne s'arrêtent pas, constat).",
    difficultes="- Reste écrit après la virgule (« 1,3 € »).\n- Oubli ou mauvaise place de la virgule au quotient (54 ou 0,54 au lieu de 5,4).\n- Croire que la division s'arrête quand il n'y a plus de chiffre à abaisser.\n- Quotient inférieur à 1 : oubli du 0 des unités ($2{,}64 \\div 8 = 0{,}33$).",
    dec=15, trace=10, entr=17,
    dec_mod="Lecture (1 min), Q1-Q5 en binômes (7 min), mise en commun avec la division posée de 7 par 4 (3 min), Q6 individuelle (3 min), question bilan (1 min)",
    dec_com="Pièces factices possibles. Coups de pouce : 1 € = 10 pièces de 10 c ; 10 c = 0,1 € ; corde 43,2 m. Résultats : $7 \\div 4 = 1{,}75$ ; $43{,}2 \\div 8 = 5{,}4$.",
    trace_cont="Définition de la division décimale, méthode (virgule au quotient en abaissant les dixièmes, zéros ajoutés, reste nul ou précision demandée), exemples $9\\,855 \\div 6 = 1\\,642{,}5$ et $986{,}3 \\div 5 = 197{,}26$, propriété admise $(a \\div b) \\times b = a$, erreur de virgule, remarque sur $10 \\div 3$.",
    bilan="« Où place-t-on la virgule ? Comment vérifier $7 \\div 4 = 1{,}75$ ? ». Consigne du travail à la maison (M1).",
    objFin="L'élève sait diviser un entier ou un décimal par un entier non nul inférieur à 10, placer la virgule au quotient et vérifier par une multiplication.",
    tice="Diaporama de questions flash. Pièces factices (1 €, 10 c, 1 c) si besoin. Calculatrice non autorisée.",
    entr_list="Vert V1-V3 / Bleu B1-B2 / Rouge R1-R3 (17 min)",
    supp="Rouge R3 ($1 \\div 1$ à $1 \\div 9$)",
    aides="- Étapes guidées, « 23 = 23,00 ».\n- Carte « virgule au quotient en abaissant les dixièmes ».\n- Ordre de grandeur donné (V3).\n- Relance R1 : « quel reste pour s'arrêter ? ».\n- Découverte : pièces factices, tableau euros / dixièmes / centièmes pré-tracé.",
    choixTravail="Mémoriser la règle de la virgule sur un dividende décimal et un dividende entier ; la vérification par multiplication sert d'autocorrection.",
    activiteTitre="Activité 3 — Partager 7 €",
    evalBilan="Question bilan : « Dans la division posée de 7 par 4, à quel moment écrit-on la virgule au quotient ? Pourquoi peut-on écrire 7 = 7,00 ? ». Bilan oral : virgule au quotient quand on abaisse le chiffre des dixièmes ; $1{,}75 \\times 4 = 7$.",
)
S[4] = dict(
    nom="Résoudre des problèmes de division",
    objectifs="- Reconnaître une division de partage (valeur d'une part) ou de groupement (nombre de parts).\n- Choisir entre division euclidienne (réponse entière, reste utile) et division décimale (part exacte).\n- Interpréter le reste (arrondir au-dessus si nécessaire) et rédiger une phrase-réponse avec l'unité.\n- Représenter la situation par un schéma en barre.",
    prereq="- Séances 1 à 3 : sens de la division, division euclidienne posée, division décimale posée.\n- Conversions : 1 L = 100 cL ; 1 h = 60 min.",
    comp=["Modéliser", "Représenter", "Communiquer", "Chercher"],
    compTexte="- **Modéliser** : reconnaître partage ou groupement ; choisir division euclidienne ou décimale.\n- **Représenter** : schéma en barre.\n- **Communiquer** : phrase-réponse avec l'unité.\n- **Chercher** : tri des questions ; problèmes à deux étapes (Rouge).",
    difficultes="- Division décimale alors qu'on demande des objets entiers (« 6,25 verres »).\n- Reste non interprété (9 plateaux au lieu de 10, 11 bus au lieu de 12).\n- Division dans le mauvais sens ($8 \\div 6$ au lieu de $6 \\div 8$).\n- Oubli de la conversion d'unités ; réponse sans unité ou sans phrase.",
    dec=15, trace=10, entr=17,
    dec_mod="Lecture du but et des quatre questions (2 min), tri en binômes (4 min), calculs A et B (5 min), mise en commun (3 min), question bilan (1 min)",
    dec_com="Cartes coup de pouce : 1 L = 100 cL ; schéma en barre ; « un demi-verre plein, est-ce un verre plein ? ». Q3 (C et D) pour les binômes rapides.",
    trace_cont="Méthode « résoudre un problème de division » (reconnaître, choisir, interpréter le reste, phrase-réponse), exemples : 536 passagers en bus de 45 places → 12 bus ; coupon de tissu $15{,}60 \\div 3 = 5{,}2$ ; 195 min = 3 h 15 min ; erreurs fréquentes.",
    bilan="« Pourquoi 12 bus et pas 11 ? ». Consigne du travail à la maison (M1, M2).",
    objFin="L'élève sait choisir la division adaptée à un problème, interpréter le reste et répondre par une phrase avec l'unité.",
    tice="Diaporama de questions flash. Cartes coup de pouce. Calculatrice non autorisée.",
    entr_list="Vert V1-V3 / Bleu B1-B4 / Rouge R1-R3 (17 min)",
    supp="Rouge R3",
    aides="- Barres déjà tracées.\n- Question « partage ou groupement ? ».\n- Carte « une table de plus pour ceux qui restent debout ».\n- Relance R2 : « combien de fois 60 dans 125 ? ».\n- Découverte : schémas en barre pré-dessinés, conversions déjà faites (150 cL, 125 cL).",
    choixTravail="Un problème de partage décimal et un problème à reste à interpréter : les deux types de raisonnement du contrôle (Ex. 3 et Ex. 4), à rédiger avec une phrase-réponse.",
    activiteTitre="Activité 4 — Le jus d'orange",
    evalBilan="Question bilan : « Comment sait-on s'il faut une division euclidienne ou une division décimale ? Que fait-on du reste dans la question C ? ». Bilan oral : $536 = 45 \\times 11 + 41$, il reste 41 passagers, donc 12 bus.",
)
S[5] = dict(
    nom="Contrôler un quotient par un ordre de grandeur ; bilan de séquence",
    objectifs="- Estimer l'ordre de grandeur d'un quotient (arrondir le dividende à un multiple simple du diviseur).\n- L'utiliser pour prévoir le nombre de chiffres du quotient et détecter un résultat aberrant (zéro oublié, virgule mal placée).\n- Faire le bilan de ses acquis (fiche « Je sais… »).",
    prereq="- Séances 1 à 4.\n- Arrondir à la dizaine, à la centaine ; tables de multiplication.",
    comp=["Raisonner", "Calculer", "Communiquer"],
    compTexte="- **Raisonner** : détecter un résultat faux sans poser ; distinguer « plausible » et « juste ».\n- **Calculer** : calcul mental d'ordres de grandeur ; divisions de révision.\n- **Communiquer** : expliquer pourquoi un résultat est faux.",
    difficultes="- Poser la division malgré la consigne.\n- Arrondi inadapté (4 872 ≈ 5 000, puis $5\\,000 \\div 8$ difficile).\n- Croire qu'un résultat plausible est forcément juste.\n- Juger un résultat faux pour une raison non pertinente (nombre de chiffres après la virgule).",
    dec=12, trace=8, entr=22,
    dec_mod="Lecture (1 min), Q1-Q2 individuelles (5 min), Q3 en binômes (2 min), mise en commun (3 min), question bilan (1 min)",
    dec_com="Copies fictives, sans aucun nom. Coups de pouce : 4 872 ≈ 4 800 ; 5 628 ≈ 5 600 ; nombre de chiffres, place de la virgule. Résultats exacts : 609 ; 15,1 ; 10,6 (juste) ; 201.",
    trace_cont="Méthode « contrôler un quotient » (ordre de grandeur, nombre de chiffres, vérification par la multiplication), exemples $75{,}5 \\div 5 = 15{,}1$ et $5\\,628 = 28 \\times 201$ ; fiche « Je sais… » du chapitre.",
    bilan="Fiche « Je sais… » (8 attendus) cochée par l'élève ; consignes pour l'évaluation (divisions posées, calculatrice non autorisée). Consigne du travail à la maison (M1 à M3).",
    objFin="L'élève sait contrôler un quotient par un ordre de grandeur et repérer un zéro oublié ou une virgule mal placée ; il connaît ses points à réviser avant l'évaluation.",
    tice="Diaporama de questions flash. Calculatrice non autorisée.",
    entr_list="Vert V1-V4 / Bleu B1-B3 (fiche miroir du contrôle) / Rouge R1-R3 (22 min)",
    supp="Rouge R3 ; Bleu B4 en classe pour les plus rapides",
    aides="- Propositions d'ordre de grandeur à entourer.\n- Carte « remplace par un nombre proche ».\n- Table des multiples de 30.\n- Découverte : nombres arrondis fournis (4 800 ; 75 ; 60 ; 5 600).",
    choixTravail="Révision du contrôle de la séance 6 : terminer la fiche miroir du contrôle, s'entraîner au contrôle par ordre de grandeur, cibler ses points faibles avec la fiche « Je sais… ».",
    activiteTitre="Activité 5 — Le détective des divisions",
    evalBilan="Question bilan : « Quelles erreurs l'ordre de grandeur permet-il de repérer ? Comment être sûr qu'un résultat est juste ? ». Bilan : fiche « Je sais… » cochée ; l'ordre de grandeur rend un résultat plausible, seule la multiplication le confirme.",
)

SEQ_ID = "dv6q8k2"
IDS = ["dv1r4sa", "dv2c7pt", "dv3e9mx", "dv4j2ou", "dv5d6gt", "dv6v3ev"]
TAG = "Nombres et calculs"

seances = []
for n in range(1, 6):
    d = S[n]
    classe_md, maison_md = exos(n)
    phases = [
        flash_phase(n),
        ph(d["dec"], "Activité de découverte", f"{d['activiteTitre']} (voir champ Activité).",
           d["dec_com"], "a", "Fiche élève, cartes coup de pouce", d["dec_mod"]),
        ph(d["trace"], "Mise en commun et institutionnalisation", d["trace_cont"],
           "Cours rédigé à recopier, au plus deux mots à trous par encadré.", "c",
           "Cahier de cours, tableau", "Collectif"),
        ph(d["entr"], "Exercices d'entraînement progressifs", d["entr_list"],
           "Parcours au choix avec le professeur ; coups de pouce Vert, relances Rouge.", "a",
           "Fiche d'exercices Vert / Bleu / Rouge", "Individuel, parcours différenciés"),
        ph(5, "Bilan de la séance et devoirs", d["bilan"], "Prépare la séance suivante.", "c",
           "Oral, tableau", "Collectif"),
    ]
    total = sum(int(p["duree"]) for p in phases)
    assert total == 55, (n, total)
    seances.append({
        "id": IDS[n - 1], "seq": SEQ_ID, "numero": n, "nom": d["nom"], "date": "", "duree": "55",
        "objectifs": d["objectifs"], "prereq": d["prereq"], "tice": d["tice"], "phases": phases,
        "objFin": d["objFin"], "travail": maison_md,
        "choixProbleme": "## Choix didactiques\n" + pistes(n),
        "difficultes": d["difficultes"], "supp": d["supp"], "comp": d["comp"], "compTexte": d["compTexte"],
        "choixTravail": d["choixTravail"], "type": "", "statut": "prete",
        "activiteTitre": d["activiteTitre"], "activite": activite(n), "trace": traces[n - 1],
        "aides": d["aides"], "evalBilan": d["evalBilan"],
        "introS": "Questions flash (8 min) puis " + d["activiteTitre"] + f" ({d['dec']} min).",
        "coursS": d["trace_cont"],
        "entrS": d["entr_list"] + "\n\n" + classe_md,
        "remLabel": "À valider par le professeur",
        "rem": "Durée de 55 min et date à confirmer. Plan B en cas de retard non rédigé (relecture, point C1).",
        "tags": f"{TAG}, Séance type", "couv": [], "imgs": [],
    })

# Séance 6 : évaluation
sujet = section(ev, "<!-- DEBUT SUJET -->", "<!-- FIN SUJET -->")
sujet = "\n".join(l for l in sujet.split("\n") if not l.startswith("**Nom :**"))
correction = section(ev, "## Correction détaillée", "<!-- FIN BAREME-CORRECTION -->")
recap = section(ev, "## Tableau récapitulatif", "## Compétence « Communiquer »")
eval_phases = [
    ph(3, "Installation", "Distribution du sujet face cachée ; rappel des consignes : divisions posées, phrases-réponses, calculatrice rangée, lecture de la grille « Communiquer ».",
       "Aucune question flash ce jour-là.", "c", "Sujet papier", "Collectif"),
    ph(50, "Passation", "Évaluation : Ex. 1 division euclidienne, Ex. 2 division décimale, Ex. 3 problèmes de groupement, Ex. 4 problèmes avec des décimaux, bonus.",
       "Coups de pouce distribués sur demande aux élèves concernés ; bonus pour les élèves qui ont fini.", "a",
       "Sujet « 6eme_Divisions_Evaluation_Sujet_v1 »", "Individuel, calculatrice non autorisée"),
    ph(2, "Ramassage", "Ramassage des copies ; annonce du retour avec correction et bilan par compétence.",
       "", "c", "—", "Collectif"),
]
assert sum(int(p["duree"]) for p in eval_phases) == 55
evalBilan = """## Attendus par compétence (barème sur 20, + 1 bonus)
- **Calculer** (Ex. 1 Q2, Ex. 2 Q1-Q2 ; 6,5 pts) : division euclidienne posée par un entier inférieur à 100 ($4\\,215 = 7 \\times 602 + 1$, zéro au quotient ; $1\\,958 = 23 \\times 85 + 3$) ; $45{,}6 \\div 10 = 4{,}56$, $7{,}2 \\div 100 = 0{,}072$, $318 \\div 1\\,000 = 0{,}318$ ; $87{,}5 \\div 7 = 12{,}5$ ; $9 \\div 4 = 2{,}25$.
- **Raisonner** (Ex. 1 Q3, Ex. 2 Q3, Ex. 3 Q2, bonus) : vérifier $23 \\times 85 + 3 = 1\\,958$ et $3 < 23$ ; ordre de grandeur $56 \\div 4 = 14$ pour rejeter 1,41 ($56{,}4 \\div 4 = 14{,}1$) ; interpréter le reste (6 cars).
- **Modéliser** (Ex. 3, Ex. 4) : reconnaître une quotition ($350 = 12 \\times 29 + 2$ ; $260 = 48 \\times 5 + 20$) et une partition décimale ($13{,}8 \\div 6 = 2{,}3$).
- **Représenter** (Ex. 4 Q1 a) : barre de 13,8 m partagée en 6 parts égales.
- **Chercher** (Ex. 4 Q2, bonus) : comparer deux prix unitaires (1,80 € et 1,90 €) ; trouver tous les dividendes 84 à 90.
- **Communiquer** (2 pts sur toute la copie + vocabulaire Ex. 1 Q1) : notations rigoureuses, phrases-réponses avec l'unité, pas d'étourderie, copie soignée.

Niveaux : Non évalué, 1 Insuffisant, 2 Fragile, 3 Satisfaisant, 4 Très bon (descripteurs par exercice dans la correction Word).

""" + clean(recap)
seances.append({
    "id": IDS[5], "seq": SEQ_ID, "numero": 6, "nom": "Évaluation — Les divisions", "date": "", "duree": "55",
    "objectifs": "Évaluer les attendus de fin de séquence : division euclidienne posée et vérifiée, vocabulaire, division décimale par un entier non nul inférieur à 10, division par 10, 100, 1 000, choix de la division et interprétation du reste, ordre de grandeur.",
    "prereq": "Séances 1 à 5 ; fiche « Je sais… » et fiche de révision de la séance 5.",
    "tice": "Aucune. Calculatrice non autorisée.",
    "phases": eval_phases,
    "objFin": "Mesurer, compétence par compétence, la maîtrise des divisions ; Communiquer sur 2 points.",
    "travail": "Aucun (retour de copie et bilan par compétence à la séance suivante).",
    "choixProbleme": "## Choix didactiques\nConception à rebours : chaque exercice correspond à un attendu de la fiche chapitre. Application directe puis approfondissement, bonus, note sur 20. Nombres choisis pour faire apparaître les erreurs fréquentes : zéro au quotient ($4\\,215 \\div 7$), reste à interpréter (cars), virgule mal placée ($56{,}4 \\div 4$), division dans le mauvais sens (croissants, cahiers). Non évalués : divisions qui ne s'arrêtent pas, lien fraction-quotient.",
    "difficultes": "- Zéro oublié au quotient (62 au lieu de 602).\n- Reste ignoré (5 cars) ou « 5,4 cars ».\n- Comparer les prix des lots au lieu des prix unitaires.\n- Virgule mal placée.",
    "supp": "Extension hors barème : « Trouve un nombre entier qui, divisé par 23, donne un quotient de 40 et le plus grand reste possible » ($23 \\times 40 + 22 = 942$).",
    "comp": ["Chercher", "Modéliser", "Représenter", "Raisonner", "Calculer", "Communiquer"],
    "compEval": ["Chercher", "Modéliser", "Représenter", "Raisonner", "Calculer", "Communiquer"],
    "compTexte": "- **Chercher** : Ex. 4 Q2, bonus.\n- **Modéliser** : Ex. 3, Ex. 4.\n- **Représenter** : Ex. 4 Q1 a (schéma en barre).\n- **Raisonner** : Ex. 1 Q3, Ex. 2 Q3, Ex. 3 Q2, bonus.\n- **Calculer** : Ex. 1, Ex. 2.\n- **Communiquer** : 2 points sur toute la copie, vocabulaire Ex. 1 Q1.",
    "choixTravail": "Pas de travail : la révision a été faite en séance 5 (fiche miroir, « Je sais… »).",
    "type": "eval", "statut": "prete",
    "activiteTitre": "Évaluation 1 — Les divisions (sujet et correction)",
    "activite": clean(sujet) + "\n\n" + clean(correction),
    "trace": "Pas de trace écrite (séance d'évaluation).",
    "aides": "- Ex. 1 Q2 b : table des multiples de 23 (23, 46, 69, 92, 115, 138, 161, 184, 207).\n- Ex. 2 Q3 : « Arrondis 56,4 à l'unité, puis calcule 56 ÷ 4 de tête. »\n- Ex. 3 : « Fais un schéma : combien de groupes de 48 avec 260 personnes ? Que deviennent les personnes restantes ? »\n- Ex. 4 Q1 a : barre déjà tracée.\n- Coup de pouce donné : pas de pénalité sur la note ; le signaler pour le niveau de compétence.\n- Tiers-temps : retirer l'Ex. 2 Q1 et proposer le bonus en option (à décider).",
    "evalBilan": evalBilan,
    "introS": "Installation (3 min) : consignes, grille « Communiquer ».",
    "coursS": "Pas de cours.",
    "entrS": "Passation individuelle (50 min).",
    "remLabel": "À valider par le professeur",
    "rem": "Place de l'évaluation en séance 6 (hors des 5 séances d'apprentissage), durée et date à valider. Numéro « Évaluation 1 » provisoire. Fichiers Word : 6eme_Divisions_Evaluation_Sujet_v1.docx et 6eme_Divisions_Evaluation_Correction_v1.docx (à régénérer après les corrections C2, C3 de la relecture).",
    "tags": f"{TAG}, Évaluation", "couv": [], "imgs": [],
})

seances.sort(key=lambda s: s["numero"])
data = {"seqs": [{
    "id": SEQ_ID, "nom": "Les divisions", "niveau": "6ème", "classe": "6ème",
    "boRef": BOREF, "bo": BO, "capacites": CAPA, "cadre": CADRE, "reco": RECO, "cov": {},
}], "seances": seances}
assert "n°15" not in json.dumps(data, ensure_ascii=False) and "n° 15" not in json.dumps(data, ensure_ascii=False)
OUT.write_text(json.dumps(data, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")
for s in seances:
    print(s["numero"], s["nom"], "phases:", [p["duree"] for p in s["phases"]],
          "somme =", sum(int(p["duree"]) for p in s["phases"]), "/", s["duree"])
