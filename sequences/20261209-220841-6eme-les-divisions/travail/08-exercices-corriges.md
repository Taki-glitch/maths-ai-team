---
title: "Les divisions : corrigés des exercices"
subtitle: "6ème — Parcours Vert, Bleu, Rouge — Séances 1 à 5 — Document professeur"
---

<!-- Mission 20261209-220841-6eme-les-divisions, étape 08 (agent Exercices). Corrigés de 08-exercices.md. -->

**Vérification.** Chaque résultat de ce corrigé a été recalculé par le script `08-exercices-verif.py` (sortie `08-exercices-verif.out.txt` : « TOUT EST VERIFIE », 481 vérifications, 100 divisions). Le script contrôle aussi le cadre du programme : divisions euclidiennes avec un diviseur entier inférieur à 100 ; divisions décimales posées avec un diviseur entier non nul inférieur à 10, quotients exacts au plus au centième (au millième pour deux items Rouge signalés : S3 R3 et S5 R1 c) ; divisions par 10, 100, 1 000 en calcul mental uniquement. Il vérifie enfin qu'aucune division de l'évaluation (`04-evaluation.md`), des découvertes et du cours prévus par le plan, ni des exercices du manuel déjà donnés (n° 27 à 51) n'est reprise.

**Sources.** Programme du cycle 3, PDF p. 13-14 (BOENJS du 17 avril 2025), et « Exemples de réussite 6e » 2025, PDF p. 4-6 (`02-extraits-bo.md`, A4, A6, B2, B3). Trois données viennent de ce document ou du plan : « quotient 13 dans la division par 4 » et 2 047 ÷ 36, 918 ÷ 17 (plan, S1 et S2). Les documents du professeur (cours « Divisions », cours « Division décimale », exercices du manuel) n'étant pas marqués « Utile = Oui », ils n'ont servi qu'à éviter les doublons et à garder le même vocabulaire (dividende = diviseur × quotient + reste, reste strictement inférieur au diviseur).

# Tableau récapitulatif

| Séance | Exercice | Couleur | Compétence(s) | Durée | Attendu du programme (BO) |
|---|---|---|---|---|---|
| S1 | V1 | Vert | Communiquer | 4 min | Désigner dividende, diviseur, quotient, reste (B3) |
| S1 | V2 | Vert | Calculer | 5 min | Division euclidienne (A6), reste < diviseur |
| S1 | V3 | Vert | Modéliser, Représenter, Communiquer | 6 min | Sens quotition (A4), problème (A6) |
| S1 | B1 | Bleu | Calculer, Communiquer | 3 min | Division euclidienne, vocabulaire (A6, B3) |
| S1 | B2 | Bleu | Calculer, Raisonner | 5 min | Division euclidienne posée, vérification (A6) |
| S1 | B3 | Bleu | Modéliser, Communiquer | 4 min | Problème de division euclidienne, quotition (A4, A6) |
| S1 | B4 | Bleu | Modéliser, Communiquer | 4 min | Problème de division euclidienne, partition (A4, A6) |
| S1 | R1 | Rouge | Chercher, Raisonner | 6 min | Reste < diviseur (B3) |
| S1 | R2 | Rouge | Raisonner | 5 min | Égalité de la division euclidienne (B3) |
| S1 | R3 | Rouge | Raisonner | 5 min | Égalité de la division euclidienne (B3) |
| S1 | M1, M2 | Maison | Calculer, Modéliser | 15 min | Division euclidienne et problème (A6) |
| S2 | V1, V2, V3 | Vert | Calculer, Raisonner | 16 min | Division euclidienne par un entier inférieur à 100 (A6) |
| S2 | B1, B2 | Bleu | Calculer | 7 min | Idem (A6) |
| S2 | B3, B4 | Bleu | Calculer, Raisonner | 9 min | Idem + ordre de grandeur (A4, A6) |
| S2 | R1 | Rouge | Chercher, Raisonner | 6 min | Division euclidienne (A6) |
| S2 | R2 | Rouge | Raisonner | 5 min | Contrôler par un ordre de grandeur (A6) |
| S2 | R3 | Rouge | Chercher, Raisonner | 5 min | Égalité de la division euclidienne (B3) |
| S2 | M1, M2 | Maison | Calculer | 15 min | Division euclidienne par un entier inférieur à 100 (A6) |
| S3 | V1, V2, V3 | Vert | Calculer, Raisonner | 15 min | Diviser un décimal par un entier non nul inférieur à 10 (A6, B2) |
| S3 | B1 | Bleu | Calculer | 11 min | Idem |
| S3 | B2 | Bleu | Raisonner | 5 min | (a ÷ b) × b = a (B2) |
| S3 | R1 | Rouge | Chercher | 6 min | Divisions qui ne s'arrêtent pas (B2), constat non évalué |
| S3 | R2, R3 | Rouge | Chercher, Raisonner | 11 min | (a ÷ b) × b = a ; division qui s'arrête (B2) |
| S3 | M1 | Maison | Calculer | 10 min | Division décimale (A6) |
| S4 | V1 | Vert | Modéliser, Représenter | 5 min | Problème de division décimale, partition (A4, A6) |
| S4 | V2, V3 | Vert | Modéliser, Communiquer | 11 min | Problème de division euclidienne, reste (A6, B3) |
| S4 | B1 | Bleu | Modéliser, Communiquer | 3 min | Problème de division décimale (B2) |
| S4 | B2, B3 | Bleu | Modéliser, Raisonner | 8 min | Problèmes de division euclidienne, interpréter le reste (B3) |
| S4 | B4 | Bleu | Modéliser, Raisonner | 5 min | Problème de division décimale, prix unitaire (A6) |
| S4 | R1 | Rouge | Chercher, Raisonner | 6 min | Problème de division décimale (A6) |
| S4 | R2 | Rouge | Modéliser, Chercher | 5 min | Division euclidienne et conversion de durée (B3) |
| S4 | R3 | Rouge | Chercher | 6 min | Division euclidienne, multiples (A6, A8) |
| S4 | M1, M2 | Maison | Modéliser, Communiquer | 15 min | Problèmes (A6) |
| S5 | V1, V2 | Vert | Raisonner | 10 min | Contrôler à l'aide d'ordres de grandeur (A4, A6) |
| S5 | V3, V4 | Vert | Calculer, Communiquer, Modéliser | 12 min | Révision division euclidienne (A6, B3) |
| S5 | B1 | Bleu | Calculer, Raisonner, Communiquer | 6 min | Révision (miroir de l'Ex. 1 du contrôle) |
| S5 | B2 | Bleu | Calculer, Raisonner | 6 min | Automatisme ÷ 10, 100, 1 000 (A5) ; division décimale ; ordre de grandeur |
| S5 | B3 | Bleu | Modéliser, Raisonner | 5 min | Problèmes de division euclidienne (miroir de l'Ex. 3) |
| S5 | B4 | Bleu | Représenter, Modéliser, Chercher | 5 min | Problèmes de division décimale (miroir de l'Ex. 4) |
| S5 | R1, R2 | Rouge | Raisonner | 12 min | Ordres de grandeur (A6) |
| S5 | R3 | Rouge | Chercher, Raisonner | 6 min | Reste < diviseur ; divisibilité par 5 (CM) |
| S5 | M1 à M3 | Maison | toutes | 20 min | Révision du contrôle |

Durées de l'entraînement en classe : 15 à 17 min par parcours en S1 à S4 (créneau de 17 min du plan), 18 à 22 min en S5 (créneau de 22 min).

**Couverture des capacités.** Division euclidienne par un entier inférieur à 100 : S1, S2, S5. Problèmes de division euclidienne : S1, S4, S5. Division décimale par un entier non nul inférieur à 10 : S3, S4, S5. Problèmes de division décimale : S4, S5. Ordres de grandeur : S2 (B3, R2), S3 (V3), S5. Automatisme ÷ 10, 100, 1 000 : S5 B2 (et questions flash). Vocabulaire et égalité de contrôle : S1, S2, S5. Chaque capacité est travaillée au moins une fois dans chacun des trois parcours, sauf l'automatisme ÷ 10, 100, 1 000, travaillé en Bleu et en questions flash (pas d'item Vert dédié).

**Niveau du parcours Bleu.** Les exercices Bleu reprennent les types de questions du contrôle avec d'autres nombres : vocabulaire sur une égalité, division euclidienne posée avec zéro au quotient (S1 B2 b, S2 B3, B4, S5 B1 a et b), diviseur entier inférieur à 100, vérification et justification du reste, division décimale d'un entier (51 ÷ 4, 33 ÷ 4) et d'un décimal, copie fausse à détecter par un ordre de grandeur, reste à interpréter au-dessus ou en dessous, comparaison de deux prix unitaires.

**Parcours Vert sans l'aide du professeur.** Chaque exercice Vert donne la table des multiples, le nombre de chiffres du quotient ou les étapes à suivre, et une carte coup de pouce. Les cartes sont reprises dans le champ JSON `aides`.

# Séance 1 : sens de la division euclidienne

## Parcours Vert

::: {custom-style="Correction"}
**V1.** 68 est le **dividende** ; 5 est le **diviseur** ; 13 est le **quotient** ; 3 est le **reste**.

Erreur fréquente : inverser quotient et diviseur (les deux sont dans le produit). Repère : le diviseur est le nombre par lequel on divise (« 68 divisé par 5 »).
:::

::: {custom-style="Correction"}
**V2.** a) 45 = 6 × **7** + **3** (42 + 3 = 45). b) 52 = 6 × **8** + **4** (48 + 4 = 52). c) 60 = 6 × **10** + **0** (60 est un multiple de 6).

Erreur fréquente : 45 = 6 × 6 + 9 ; l'égalité est vraie, mais le reste 9 est supérieur à 6 : on pouvait faire un groupe de plus. Repère : toujours comparer le reste au diviseur.
:::

::: {custom-style="Correction"}
**V3.** a) C'est un **groupement** : on cherche le nombre de cartons (combien de fois 8 dans 59 ?).

b) 8 × 7 = 56 et 8 × 8 = 64 > 59 : 8 va **7 fois** dans 59.

c) 59 = 8 × **7** + **3**.

d) *L'apiculteur remplit 7 cartons et il reste 3 pots hors des cartons.*

Erreur fréquente : répondre « 7,3 cartons » ou « 3 cartons » (confusion quotient et reste). Repère : le quotient compte les cartons, le reste compte des pots.
:::

## Parcours Bleu

::: {custom-style="Correction"}
**B1.** Division posée : 31 : 5 fois 6 (6 × 5 = 30), reste 1 ; on abaisse 4 : 14 : 2 fois 6 (6 × 2 = 12), reste 2.

a) Dividende **314**, diviseur **6**, quotient **52**, reste **2**.

b) **314 = 6 × 52 + 2** (312 + 2 = 314, et 2 < 6).
:::

::: {custom-style="Correction"}
**B2.** a) 52 : 6 fois 8 (48), reste 4 ; 49 : 6 fois 8 (48), reste 1. Quotient **66**, reste **1** : 529 = 8 × 66 + 1.

b) 7 : 1 fois 7, reste 0 ; on abaisse 0 : 0 fois 7, on écrit **0** au quotient ; on abaisse 6 : 0 fois 7, on écrit **0**, reste 6. Quotient **100**, reste **6** : 706 = 7 × 100 + 6.

c) 12 : 3 fois 4, reste 0 ; 6 : 1 fois 4, reste 2 ; 23 : 5 fois 4 (20), reste 3. Quotient **315**, reste **3** : 1 263 = 4 × 315 + 3.

Erreur fréquente (b) : quotient 1 ou 10 (zéros oubliés). Repère : 7 × 100 = 700 est proche de 706, le quotient a 3 chiffres.
:::

::: {custom-style="Correction"}
**B3.** On cherche combien de fois 9 dans 134 (groupement) : division euclidienne de 134 par 9. 134 = 9 × 14 + 8 (126 + 8 = 134 et 8 < 9).

*Le fleuriste peut faire 14 bouquets complets et il lui restera 8 tulipes.*

Erreur fréquente : répondre 15 bouquets ; un bouquet de 8 tulipes n'est pas complet.
:::

::: {custom-style="Correction"}
**B4.** On partage 220 en 6 parts égales (partage) : division euclidienne de 220 par 6. 220 = 6 × 36 + 4 (216 + 4 = 220 et 4 < 6).

*Chaque joueur reçoit 36 billes et il reste 4 billes.*

Remarque : même calcul qu'un groupement, mais le quotient représente ici la valeur d'une part.
:::

## Parcours Rouge

::: {custom-style="Correction"}
**R1.** Le nombre s'écrit 4 × 13 + reste, avec un reste inférieur à 4, donc égal à 0, 1, 2 ou 3. 4 × 13 = 52. Les nombres possibles sont **52, 53, 54 et 55**. Il n'y en a pas d'autre : 56 = 4 × 14 donne un quotient de 14, et 51 = 4 × 12 + 3 donne un quotient de 12.

Relances : « Quel est le plus petit reste possible ? Le plus grand ? » ; « Combien de nombres aurais-tu trouvé avec le diviseur 9 ? » (9 nombres).
:::

::: {custom-style="Correction"}
**R2.** a) 8 × 8 + 11 = 75 est juste, mais le reste 11 est supérieur à 8 : **ce n'est pas** une division euclidienne. Correction : **75 = 8 × 9 + 3**.

b) 7 × 13 + 9 = 100, mais 9 > 7 : à corriger en **100 = 7 × 14 + 2**.

c) 9 × 6 + 7 = 61 et 7 < 9 : **c'est bien** la division euclidienne de 61 par 9 (quotient 6, reste 7).

Relance : « Dans le a), combien de fois peut-on encore enlever 8 au reste 11 ? »
:::

::: {custom-style="Correction"}
**R3.** Le reste est inférieur au diviseur 7 : le plus grand reste possible est **6**. Dividende = 7 × 15 + 6 = 105 + 6 = **111**. Contrôle : 111 = 7 × 15 + 6 et 6 < 7.

Relance : « Et si le reste valait 7 ? » (on obtiendrait 112 = 7 × 16 : le quotient change).
:::

## À la maison

::: {custom-style="Correction"}
**M1.** 46 : 9 fois 5 (45), reste 1 ; 17 : 3 fois 5 (15), reste 2. Quotient **93**, reste **2** : 467 = 5 × 93 + 2 et 2 < 5.

**M2.** 85 = 9 × 9 + 4 (81 + 4 = 85 et 4 < 9). *On peut remplir 9 étagères complètes et il reste 4 jeux.*

**Choix du travail.** Mémoriser le vocabulaire et l'égalité de contrôle (fixés en classe) ; entretenir la technique posée à diviseur inférieur à 10 (CM1) ; préparer la séance 2, qui reprend la même technique avec un diviseur plus grand.
:::

# Séance 2 : technique posée (diviseur entier inférieur à 100)

## Parcours Vert

::: {custom-style="Correction"}
**V1.** a) 13 × 6 = 78 et 13 × 7 = 91 > 85 : **6 fois**, reste 85 − 78 = 7.

b) On abaisse 1 : 71. 13 × 5 = 65 et 13 × 6 = 78 > 71 : **5 fois**, reste 71 − 65 = 6.

c) Quotient **65**, reste **6**. Vérification : 13 × 65 + 6 = 845 + 6 = 851.
:::

::: {custom-style="Correction"}
**V2.** a) 25 × 6 = 150 : **6 fois** dans 153, reste 3.

b) On abaisse 8 : 38. 25 va **1 fois** dans 38, reste 13.

c) Quotient **61**, reste **13** : **1 538 = 25 × 61 + 13** (1 525 + 13) et 13 < 25.
:::

::: {custom-style="Correction"}
**V3.** a) 21 va **1 fois** dans 21, reste 0.

b) 21 va **0 fois** dans 4 : on écrit **0** au quotient.

c) On abaisse 0 : 40. 21 va **1 fois** dans 40, reste 19.

d) Quotient **101**, reste **19** : 21 × 101 + 19 = 2 121 + 19 = 2 140 et 19 < 21.

Erreur fréquente : quotient 11 (zéro oublié). Repère : le quotient annoncé a 3 chiffres ; 21 × 11 = 231 est très loin de 2 140.
:::

## Parcours Bleu

::: {custom-style="Correction"}
**B1.** 36 ne va pas dans 20 : on commence par 204. 36 × 5 = 180, reste 24 ; on abaisse 7 : 247. 36 × 6 = 216, reste 31.

Quotient **56**, reste **31** : 2 047 = 36 × 56 + 31 et 31 < 36.

Erreur fréquente : prendre 36 × 6 = 216 > 204 au premier pas. Repère : le produit ne doit jamais dépasser le nombre partiel.
:::

::: {custom-style="Correction"}
**B2.** 91 : 17 × 5 = 85, reste 6 ; on abaisse 8 : 68 = 17 × 4, reste 0.

Quotient **54**, reste **0** : 918 = 17 × 54. Le reste est nul : **918 est un multiple de 17** (17 est un diviseur de 918, 918 est divisible par 17).
:::

::: {custom-style="Correction"}
**B3.** a) 56 × 100 = 5 600 et 56 × 1 000 = 56 000. Comme 5 600 ≤ 5 730 < 56 000, le quotient est compris entre 100 et 1 000 : il a **3 chiffres**.

b) 57 : 1 fois 56, reste 1 ; on abaisse 3 : 13, 56 va **0 fois**, on écrit 0 ; on abaisse 0 : 130, 56 × 2 = 112, reste 18.

Quotient **102**, reste **18** : 5 730 = 56 × 102 + 18.
:::

::: {custom-style="Correction"}
**B4.** 32 : 2 fois 16, reste 0 ; on abaisse 5 : 5, 16 va **0 fois**, on écrit 0 ; on abaisse 3 : 53, 16 × 3 = 48, reste 5.

Quotient **203**, reste **5**. Vérification : **16 × 203 + 5 = 3 248 + 5 = 3 253**. Le reste 5 est possible car il est inférieur au diviseur 16 : on ne peut pas faire un groupe de 16 de plus.

Erreur fréquente : quotient 23 (zéro oublié). Repère : 3 200 ÷ 16 = 200, le quotient a 3 chiffres.
:::

## Parcours Rouge

::: {custom-style="Correction"}
**R1.** Le dividende vaut 34 × 5■ + 12, avec un quotient entre 50 et 59. On essaie : 34 × 50 + 12 = 1 712 ; 34 × 51 + 12 = 1 746 ; 34 × 52 + 12 = 1 780 ; 34 × 53 + 12 = 1 814 ; 34 × 54 + 12 = 1 848 … Seul 1 814 a la forme 1 8 ■ 4. Les chiffres cachés sont **1** (dividende **1 814**) et **3** (quotient **53**). Vérification par la division posée : 181 : 5 fois 34 (170), reste 11 ; 114 : 3 fois 34 (102), reste 12.

Relance : « Le chiffre des unités du dividende est 4 : quel doit être le chiffre des unités de 34 × 5■ ? » (2, car 2 + 12 se termine par 4 : quotient 53 ou 58 ; or 34 × 58 + 12 = 1 984 ne commence pas par 1 8, il reste 53).
:::

::: {custom-style="Correction"}
**R2.** a) 32 × 25 + 13 = 800 + 13 = 813, très loin de 6 573. Autre argument : 6 400 ÷ 32 = 200, le quotient doit être proche de 200 et avoir 3 chiffres.

b) 65 : 2 fois 32 (64), reste 1 ; on abaisse 7 : 17, 32 va **0 fois** ; on abaisse 3 : 173, 32 × 5 = 160, reste 13. Quotient **205**, reste **13** : 6 573 = 32 × 205 + 13. L'erreur : **le zéro du quotient a été oublié**.
:::

::: {custom-style="Correction"}
**R3.** Exemple : 89 = 45 × 1 + 44 ; le nombre suivant 90 = 45 × 2 + 0 : le reste est **0**.

En général : le nombre s'écrit 45 × q + 44. Le suivant vaut 45 × q + 45 = 45 × (q + 1) : c'est un multiple de 45, donc le reste est **toujours 0**.

Relance : « Prends un deuxième exemple avec un quotient plus grand (45 × 10 + 44 = 494) » ; « Que vaut le reste du nombre suivant si le premier reste était 43 ? » (44).
:::

## À la maison

::: {custom-style="Correction"}
**M1.** 45 : 1 fois 45, reste 0 ; 9 : 0 fois 45 (zéro au quotient) ; 93 : 2 fois 45 (90), reste 3. Quotient **102**, reste **3** : 45 × 102 + 3 = 4 590 + 3 = 4 593 et 3 < 45.

**M2.** 172 : 2 fois 62 (124), reste 48 ; 489 : 7 fois 62 (434), reste 55. Quotient **27**, reste **55** : 62 × 27 + 55 = 1 674 + 55 = 1 729 et 55 < 62.

Erreur fréquente : reste 55 jugé « trop grand » ; il est inférieur à 62, il est donc correct.

**Choix du travail.** Entretien de la technique (une division avec zéro au quotient, une avec un grand reste) ; la vérification par l'égalité permet à l'élève de s'autocorriger à la maison.
:::

# Séance 3 : division décimale (diviseur entier non nul inférieur à 10)

## Parcours Vert

::: {custom-style="Correction"}
**V1.** a) 7 × 4 = 28 : **4 fois**, reste 3. b) On abaisse 5 et on place la virgule : 35 = 7 × 5, **5 fois**, reste 0. c) **31,5 ÷ 7 = 4,5**. Vérification : 7 × 4,5 = 31,5.
:::

::: {custom-style="Correction"}
**V2.** a) 23 = 4 × **5** + **3**. b) Virgule au quotient ; 30 : **7 fois** 4 (28), reste 2. c) 20 : **5 fois** 4, reste 0. d) **23 ÷ 4 = 5,75**. Vérification : 4 × 5,75 = 23.

Erreur fréquente : s'arrêter à « 5 reste 3 » (division euclidienne). Repère : la consigne demande le quotient exact.
:::

::: {custom-style="Correction"}
**V3.** a) 9 ÷ 3 = 3 : le quotient sera proche de **3**. b) 8 : 2 fois 3, reste 2 ; on abaisse 5 (virgule) : 25, 8 fois 3 (24), reste 1 ; 12 : 4 fois 3, reste 0. **8,52 ÷ 3 = 2,84**. c) 3 × 2,84 = 8,52.

Erreur fréquente : 28,4 ou 284 (virgule oubliée). Repère : l'ordre de grandeur 3.
:::

## Parcours Bleu

::: {custom-style="Correction"}
**B1.**

a) 9 : 1 fois 6, reste 3 ; 32 : 5 fois 6, reste 2 ; virgule, 24 : 4 fois 6. **92,4 ÷ 6 = 15,4** ; 6 × 15,4 = 92,4.

b) 5 : 1 fois 4, reste 1 ; 11 : 2 fois 4, reste 3 ; virgule (51 = 51,00), 30 : 7 fois 4, reste 2 ; 20 : 5 fois 4. **51 ÷ 4 = 12,75** ; 4 × 12,75 = 51.

c) 10 : 1 fois 9, reste 1 ; 16 : 1 fois 9, reste 7 ; virgule, 72 : 8 fois 9. **106,2 ÷ 9 = 11,8** ; 9 × 11,8 = 106,2.

d) 7 : 1 fois 5, reste 2 ; virgule, 23 : 4 fois 5, reste 3 ; 35 : 7 fois 5. **7,35 ÷ 5 = 1,47** ; 5 × 1,47 = 7,35.

e) 2 : 0 fois 8, on écrit **0** puis la virgule ; 26 : 3 fois 8, reste 2 ; 24 : 3 fois 8. **2,64 ÷ 8 = 0,33** ; 8 × 0,33 = 2,64.

Erreurs fréquentes : en e), écrire 33 ou 3,3 (le 0 des unités et la virgule sont oubliés) ; en c), écrire 1,18 (un chiffre du quotient sauté). Repères : 2,64 < 8 donc le quotient est inférieur à 1 ; 106,2 ÷ 9 est proche de 108 ÷ 9 = 12.
:::

::: {custom-style="Correction"}
**B2.** a) 6 × 5,7 = 34,2 : **juste**. b) 5 × 3,6 = 18 : **juste**. c) 9 × 4,06 = 36,54 ≠ 41,4 : **faux**. Division posée : 41 : 4 fois 9 (36), reste 5 ; virgule, 54 : 6 fois 9. **41,4 ÷ 9 = 4,6**.

Erreur repérée en c) : un zéro ajouté au quotient sans raison (on n'abaisse aucun chiffre qui donne 0 fois 9).
:::

## Parcours Rouge

::: {custom-style="Correction"}
**R1.** a) 10 : 3 fois 3, reste 1 ; on ajoute un zéro : 10, 3 fois 3, reste 1 ; et ainsi de suite. 10 ÷ 3 = 3,3333… : le reste 1 revient toujours, **la division ne s'arrête pas** (le chiffre 3 se répète).

b) 25 : 4 fois 6, reste 1 ; 10 : 1 fois 6, reste 4 ; 40 : 6 fois 6, reste 4 ; 40 … : 25 ÷ 6 = 4,1666… : le reste 4 revient, **la division ne s'arrête pas**.

Constat seulement (non évalué) : dès qu'un reste déjà rencontré revient, les mêmes chiffres se répètent au quotient.

Relance : « Quel reste devrait-on obtenir pour que la division s'arrête ? » (0).
:::

::: {custom-style="Correction"}
**R2.** a) Si n ÷ 7 = 2,35, alors n = 2,35 × 7 = **16,45** (propriété (a ÷ b) × b = a). Vérification : 16,45 ÷ 7 = 2,35 (16 : 2 fois 7, reste 2 ; virgule, 24 : 3 fois 7, reste 3 ; 35 : 5 fois 7).

b) n = 0,45 × 8 = **3,6**. Vérification : 3,6 ÷ 8 = 0,45.

Relance : « Pour trouver le nombre de départ, quelle opération défait la division par 7 ? »
:::

::: {custom-style="Correction"}
**R3.** La division s'arrête pour les diviseurs **1, 2, 4, 5 et 8** : 1 ÷ 1 = 1 ; 1 ÷ 2 = 0,5 ; 1 ÷ 4 = 0,25 ; 1 ÷ 5 = 0,2 ; 1 ÷ 8 = 0,125. Elle ne s'arrête pas pour 3, 6, 7 et 9 (1 ÷ 3 = 0,333… ; 1 ÷ 6 = 0,1666… ; 1 ÷ 7 = 0,142857… ; 1 ÷ 9 = 0,111…).

Item au millième, réservé au Rouge. Relance : « Regarde les diviseurs qui marchent : que remarques-tu sur leurs liens avec 10, 100, 1 000 ? » (ce sont des diviseurs de 10, 100 ou 1 000 ; observation seulement).
:::

## À la maison

::: {custom-style="Correction"}
**M1.** a) 74 : 9 fois 8 (72), reste 2 ; virgule, 24 : 3 fois 8. **74,4 ÷ 8 = 9,3** ; 8 × 9,3 = 74,4.

b) 27 : 4 fois 6 (24), reste 3 ; virgule (27 = 27,0), 30 : 5 fois 6. **27 ÷ 6 = 4,5** ; 6 × 4,5 = 27.

**Choix du travail.** Mémoriser la règle de la virgule sur un dividende décimal et un dividende entier ; la vérification par multiplication sert d'autocorrection.
:::

# Séance 4 : problèmes de division

## Parcours Vert

::: {custom-style="Correction"}
**V1.** a) **Partage** : on cherche la valeur d'une part (la longueur d'un morceau). b) 8 : 1 fois 5, reste 3 ; virgule, 35 : 7 fois 5. 8,5 ÷ 5 = 1,7. c) *Chaque morceau mesure 1,7 m.*

Erreur fréquente : division euclidienne (« 1 morceau, reste 3 ») ; ici la longueur se partage exactement, on veut le quotient décimal.
:::

::: {custom-style="Correction"}
**V2.** a) **Groupement** : combien de fois **6** dans **70** ? b) 70 = 6 × **11** + **4** (66 + 4). c) *Le cuisinier remplit 11 boîtes et il reste 4 œufs.*
:::

::: {custom-style="Correction"}
**V3.** a) 52 = 8 × **6** + **4**. b) Avec 6 tables : 6 × 8 = **48** personnes assises, **4** personnes debout. c) Il faut une table de plus pour ces 4 personnes : *il faut installer 7 tables.*

Erreur fréquente : répondre 6 tables (le reste est oublié).
:::

## Parcours Bleu

::: {custom-style="Correction"}
**B1.** On cherche combien de fois 4 € dans 18,80 € (groupement, réponse décimale) : 18,8 ÷ 4 = 4,7 (18 : 4 fois 4, reste 2 ; virgule, on abaisse 8 : 28, 7 fois 4). Vérification : 4 × 4,7 = 18,8.

*La couturière a acheté 4,7 m de tissu.*

Erreur fréquente : 18,80 × 4 = 75,20 (opération inversée). Repère : avec 18,80 € à 4 € le mètre, on a un peu moins de 5 m (20 ÷ 4 = 5).
:::

::: {custom-style="Correction"}
**B2.** Division euclidienne de 618 par 26 : 61 : 2 fois 26 (52), reste 9 ; 98 : 3 fois 26 (78), reste 20. **618 = 26 × 23 + 20**.

23 rangées complètes accueillent 598 spectateurs ; il reste 20 spectateurs sans place, il faut donc une rangée de plus.

*Il faut ouvrir 24 rangées.*

Erreur fréquente : 23 rangées (reste ignoré).
:::

::: {custom-style="Correction"}
**B3.** Division euclidienne de 1 000 par 34 : 100 : 2 fois 34 (68), reste 32 ; 320 : 9 fois 34 (306), reste 14. **1 000 = 34 × 29 + 14**.

*L'artisan peut fabriquer 29 bracelets complets et il lui restera 14 perles.*

Ici, on garde le quotient sans l'augmenter : 14 perles ne suffisent pas pour un bracelet. Comparer avec B2 (reste à arrondir au-dessus).
:::

::: {custom-style="Correction"}
**B4.** Prix d'une bouteille du pack A : 9,30 ÷ 6 = **1,55 €** (9 : 1 fois 6, reste 3 ; virgule, 33 : 5 fois 6, reste 3 ; 30 : 5 fois 6).

Prix d'une bouteille du pack B : 6,40 ÷ 4 = **1,60 €** (6 : 1 fois 4, reste 2 ; virgule, 24 : 6 fois 4).

*La bouteille est moins chère dans le pack A : 1,55 € contre 1,60 €.*

Erreur fréquente : comparer 9,30 € et 6,40 € (prix des packs, pas d'une bouteille).
:::

## Parcours Rouge

::: {custom-style="Correction"}
**R1.** Prix d'un crayon : lot 1 : 3,40 ÷ 4 = **0,85 €** ; lot 2 : 4,98 ÷ 6 = **0,83 €** ; lot 3 : 7,56 ÷ 9 = **0,84 €**.

Classement du plus avantageux au moins avantageux : **lot 2 (0,83 €), lot 3 (0,84 €), lot 1 (0,85 €)**.

Relance : « Les prix sont très proches : peux-tu conclure avec un simple ordre de grandeur ? » (non, il faut le calcul exact).
:::

::: {custom-style="Correction"}
**R2.** Étape 1 : combien de fois 8 pages dans 1 000 pages ? 1 000 = 8 × 125 : il faut **125 minutes**.

Étape 2 : conversion : 125 = 60 × 2 + 5, donc 125 min = 2 h 5 min.

*L'imprimante met 2 h 5 min pour imprimer 1 000 pages.*

Erreur fréquente : écrire 1,25 h ou « 1 h 25 min » (confusion avec l'écriture décimale). Relance : « Combien de minutes dans une heure ? Combien de fois 60 dans 125 ? »
:::

::: {custom-style="Correction"}
**R3.** Si on enlève 1 personne, le nombre restant est un multiple de 4, de 5 et de 6. Les multiples communs de 4, 5 et 6 inférieurs à 100 : 60 (et 0). Le groupe compte donc **61 personnes**.

Vérification : 61 = 4 × 15 + 1 ; 61 = 5 × 12 + 1 ; 61 = 6 × 10 + 1.

Relance : « Écris la liste des nombres qui donnent un reste 1 dans la division par 5 et par 6, puis cherche ceux qui conviennent aussi pour 4. »
:::

## À la maison

::: {custom-style="Correction"}
**M1.** Partage en 7 parts égales : 6,3 ÷ 7 = 0,9 (6 : 0 fois 7 ; virgule, 63 : 9 fois 7). *Chaque sachet contient 0,9 kg de farine.* Vérification : 7 × 0,9 = 6,3.

**M2.** 478 = 9 × 53 + 1 (47 : 5 fois 9, reste 2 ; 28 : 3 fois 9, reste 1). 53 minibus pleins, 1 supporter sans place : *il faut réserver 54 minibus.*

**Choix du travail.** Un problème de partage décimal et un problème à reste à interpréter : les deux types de raisonnement du contrôle (Ex. 3 et Ex. 4), à rédiger avec une phrase-réponse.
:::

# Séance 5 : ordre de grandeur et révision

## Parcours Vert

::: {custom-style="Correction"}
**V1.** a) 3 600 ÷ 6 = 600 : **600** (valeur exacte : 598). b) 40 ÷ 8 = 5 : **5** (valeur exacte : 5,2). c) 3 000 ÷ 30 = 100 ; la proposition la plus proche est **90** (valeur exacte : quotient 93, reste 10).
:::

::: {custom-style="Correction"}
**V2.** a) **Faux** : 5 600 ÷ 7 = 800, le quotient est proche de 800, pas de 86 (valeur exacte : 806 ; zéro oublié).

b) **Vrai** : 28 ÷ 4 = 7, et 6,9 est proche de 7 (vérification : 4 × 6,9 = 27,6).

c) **Faux** : 50 ÷ 5 = 10, le quotient est proche de 10 (valeur exacte : 9,7 ; virgule mal placée).
:::

::: {custom-style="Correction"}
**V3.** a) Dividende **1 337**, diviseur **9**, quotient **148**, reste **5**.

b) 6 : 1 fois 5, reste 1 ; 19 : 3 fois 5, reste 4 ; 44 : 8 fois 5, reste 4. Quotient **138**, reste **4** : 694 = 5 × 138 + 4.
:::

::: {custom-style="Correction"}
**V4.** a) 230 = 30 × **7** + **20** (210 + 20). b) *Le fermier remplit 7 plateaux et il reste 20 œufs.*
:::

## Parcours Bleu (fiche de révision)

::: {custom-style="Correction"}
**B1.** 1. Dividende **7 304**, diviseur **52**, quotient **140**, reste **24**.

2. a) 63 : 7 fois 9, reste 0 ; 2 : **0 fois** 9 ; 23 : 2 fois 9 (18), reste 5. Quotient **702**, reste **5**.

b) 268 : 7 fois 38 (266), reste 2 ; on abaisse 3 : 23, 38 va **0 fois**, on écrit 0. Quotient **70**, reste **23**.

3. **38 × 70 + 23 = 2 660 + 23 = 2 683**. Le reste 23 est possible car 23 < 38.

Erreurs fréquentes : 72 au lieu de 702 ; 7 au lieu de 70 (le dernier zéro est oublié quand on s'arrête trop tôt). Repère : 2 700 ÷ 38 ≈ 2 800 ÷ 40 = 70.
:::

::: {custom-style="Correction"}
**B2.** 1. a) 63,9 ÷ 10 = **6,39** ; b) 4,5 ÷ 100 = **0,045** ; c) 2 075 ÷ 1 000 = **2,075**.

2. a) 10 : 2 fois 5 ; 4 : **0 fois** 5, reste 4 ; virgule, 45 : 9 fois 5. **104,5 ÷ 5 = 20,9** ; 5 × 20,9 = 104,5.

b) 33 : 8 fois 4, reste 1 ; virgule, 10 : 2 fois 4, reste 2 ; 20 : 5 fois 4. **33 ÷ 4 = 8,25** ; 4 × 8,25 = 33.

3. 91,8 est proche de 90 et 90 ÷ 6 = 15 : le quotient doit être proche de 15, donc 1,53 est dix fois trop petit (et 6 × 1,53 = 9,18, pas 91,8). Division posée : 9 : 1 fois 6, reste 3 ; 31 : 5 fois 6, reste 1 ; virgule, 18 : 3 fois 6. **91,8 ÷ 6 = 15,3**.

Erreur fréquente en 2 a) : 2,9 (zéro oublié). Repère : 100 ÷ 5 = 20.
:::

::: {custom-style="Correction"}
**B3.** 1. 425 = 15 × 28 + 5 (42 : 2 fois 15, reste 12 ; 125 : 8 fois 15, reste 5). *Le pépiniériste remplit 28 plateaux complets et il reste 5 plants.*

2. 317 = 52 × 6 + 5 (52 × 6 = 312). 6 navettes emmènent 312 personnes ; il en reste 5, il faut une navette de plus. *Il faut prévoir 7 navettes.*
:::

::: {custom-style="Correction"}
**B4.** 1. Barre de 16,2 m partagée en 9 parts égales, une part marquée « ? m ». 16 : 1 fois 9, reste 7 ; virgule, 72 : 8 fois 9. 16,2 ÷ 9 = 1,8. *Chaque morceau mesure 1,8 m.*

2. Lot de 5 : 8,75 ÷ 5 = **1,75 €** ; lot de 2 : 3,60 ÷ 2 = **1,80 €**. *Le lot de 5 est le plus avantageux : le savon y coûte 1,75 € contre 1,80 €.*
:::

## Parcours Rouge

::: {custom-style="Correction"}
**R1.** Le dividende est divisé par 10, 100, 1 000 : le quotient aussi. a) **147,6 ÷ 6 = 24,6** (≈ 150 ÷ 6 = 25) ; b) **14,76 ÷ 6 = 2,46** (≈ 15 ÷ 6, entre 2 et 3) ; c) **1,476 ÷ 6 = 0,246** (1,476 < 6, quotient inférieur à 1). Vérification posée de a) : 14 : 2 fois 6, reste 2 ; 27 : 4 fois 6, reste 3 ; virgule, 36 : 6 fois 6.

Item c) au millième, réservé au Rouge.
:::

::: {custom-style="Correction"}
**R2.** a) 23 × 100 = 2 300 ≤ 8 050 < 23 000 : quotient à **3 chiffres** (exact : 8 050 = 23 × 350). 23 × 10 = 230 ≤ 1 610 < 2 300 : quotient à **2 chiffres** (exact : 1 610 = 23 × 70).

b) Le quotient a 3 chiffres dès qu'il vaut au moins 100 : le plus petit dividende est **47 × 100 = 4 700** (4 699 = 47 × 99 + 46 a un quotient de 2 chiffres).
:::

::: {custom-style="Correction"}
**R3.** Le nombre s'écrit 8 × 25 + reste, avec un reste de 0 à 7 : **200, 201, 202, 203, 204, 205, 206, 207**. Divisibles par 5 (chiffre des unités 0 ou 5) : **200 et 205**.

Relance : « Combien de nombres trouverais-tu avec le diviseur 47 ? » (47).
:::

## À la maison

::: {custom-style="Correction"}
**M1.** Voir B4.

**M2.** a) 7 200 ÷ 24 = 300 : le quotient est proche de 300, il a **3 chiffres**. b) 71 : 2 fois 24 (48), reste 23 ; 232 : 9 fois 24 (216), reste 16 ; 168 : 7 fois 24, reste 0. Quotient **297**, reste **0** : 7 128 = 24 × 297.

**M3.** Autoévaluation (fiche « Je sais… » produite par l'agent Cours).

**Choix du travail.** Révision du contrôle de la séance 6 : terminer la fiche miroir du contrôle, s'entraîner au contrôle par ordre de grandeur, cibler ses points faibles avec la fiche « Je sais… ».
:::

# Champs pour le JSON CreateDocMaths

Un bloc par séance, à reprendre par l'agent CreateDocMaths.

| Séance | `supp` (exercices supplémentaires) | `aides` (coups de pouce Vert, relances Rouge) | `entrS` (entraînement en séance) | `travail` (à la maison) | `choixTravail` |
|---|---|---|---|---|---|
| S1 | Rouge R3 ; manuel n° 41 (déjà distribué, non repris) | Bande des multiples de 6 et de 8 ; « le dividende est seul de l'autre côté du signe = » ; relance R1 : « plus petit et plus grand reste ? » | Vert V1-V3 / Bleu B1-B4 / Rouge R1-R3 (17 min) | M1 : 467 ÷ 5 posée + égalité ; M2 : 85 jeux, étagères de 9 | Mémoriser le vocabulaire et l'égalité ; entretenir la technique du CM1 ; préparer S2 |
| S2 | Rouge R3 | Tables des multiples de 13, 25, 21 ; nombre de chiffres du quotient donné ; carte « on écrit 0 au quotient » ; relance R1 : chiffre des unités | Vert V1-V3 / Bleu B1-B4 / Rouge R1-R3 (17 min) | M1 : 4 593 ÷ 45 ; M2 : 1 729 ÷ 62, avec vérification | Entretien de la technique ; autocorrection par l'égalité |
| S3 | Rouge R3 (1 ÷ 1 à 1 ÷ 9) | Étapes guidées, « 23 = 23,00 » ; carte « virgule au quotient en abaissant les dixièmes » ; ordre de grandeur donné (V3) ; relance R1 : « quel reste pour s'arrêter ? » | Vert V1-V3 / Bleu B1-B2 / Rouge R1-R3 (17 min) | M1 : 74,4 ÷ 8 et 27 ÷ 6 + vérification | Mémoriser la place de la virgule ; autocorrection par multiplication |
| S4 | Rouge R3 | Barres déjà tracées ; question « partage ou groupement ? » ; carte « une table de plus pour ceux qui restent debout » ; relance R2 : « combien de fois 60 dans 125 ? » | Vert V1-V3 / Bleu B1-B4 / Rouge R1-R3 (17 min) | M1 : farine 6,3 kg en 7 sachets ; M2 : 478 supporters, minibus de 9 places | Les deux types de problèmes du contrôle (Ex. 3, Ex. 4), phrase-réponse |
| S5 | Rouge R3 ; Bleu B4 en classe pour les plus rapides | Propositions d'ordre de grandeur à entourer ; carte « remplace par un nombre proche » ; table des multiples de 30 | Vert V1-V4 / Bleu B1-B3 (fiche miroir du contrôle) / Rouge R1-R3 (22 min) | M1 : B4 ; M2 : 7 128 ÷ 24 avec ordre de grandeur ; M3 : fiche « Je sais… » | Révision ciblée avant l'évaluation de S6 |

# Notes pour le professeur

- **Figures** : les barres de S1 V3, S4 V1, S4 V2 sont des tableaux Word simples (imprimables en noir et blanc). Si une version graphique est souhaitée (barre partagée, gabarit de potence pour le Vert de S2 et S3), la demander à l'agent Figures.

- **Contextes** : neutres (apiculteur, fleuriste, cuisinier, salle de spectacle, imprimante…), aucun prénom, aucune donnée d'élève.

- **Calculatrice** : jamais nécessaire. Les seules divisions par un entier supérieur ou égal à 10 sont des divisions euclidiennes (diviseur entier inférieur à 100).

- **Critères de divisibilité** : seul le critère par 5 apparaît (S5 R3), conforme au cycle 3.

- **À valider** : les divisions 2 047 ÷ 36 et 918 ÷ 17 sont suggérées par le plan pour le Bleu de S2 ; s'assurer que l'agent Cours ne les prend pas comme exemples.
