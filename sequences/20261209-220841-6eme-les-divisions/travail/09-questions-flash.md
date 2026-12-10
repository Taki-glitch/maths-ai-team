# Questions flash : 6ème, « Les divisions »

Mission 20261209-220841-6eme-les-divisions, étape « questions-flash » (fiche `references/agents/06-questions-flash.md`).
Entrées : `03-fiche-chapitre.md`, `05-plan-sequence.md` (commandes par séance, 8 min de questions flash), `02-extraits-bo.md`, `02-bibliotheque.md`, `references/style-prof.md`.

## Cadre

- **Durée** : 8 min par séance (plan de séquence) : installation 30 s, 6 questions, puis rappel ou transition « À vos cahiers ! ». Le total de chaque séance est recalculé par code (480 s).
- **Contenu** : uniquement des notions vues au cours moyen et des automatismes de 6ème qui les prolongent. Diviseurs : un seul chiffre, ou 10, 100, 1 000 (automatisme), ou 60 pour une conversion de durée. Aucune division posée longue, aucun diviseur supérieur à 9 hors de ces cas, aucun diviseur non entier.
- **Format** (style du professeur, `02-bibliotheque.md` § 4, règles 1 et 2, vues 2 fois) : diaporama « Questions Flash — [thème] », une question par diapositive, le corrigé sur la diapositive suivante avec la **procédure de calcul en ligne**, puis une diapositive « À vos cahiers ! ». Modèles cités : « Questions Flash — Rappels de Calculs (6ème) » et « Questions Flash — Divisions décimales (Séance 3) » (documents du professeur à faire valider, colonne « Utile ? » vide dans l'index).
- **Modalités** : ardoise (« Top chrono — sur l'ardoise »), oral, un Vrai/Faux justifié en S5 (observation isolée du professeur, à confirmer).
- **Nombres** : aucun calcul de l'évaluation n'est repris (liste du plan § 3) ; contrôle par code.
- **Vérification** : toutes les réponses sont recalculées dans `09-questions-flash-verif.py`, sortie `09-questions-flash-verif.out.txt` : « TOUT EST VERIFIE ».

### Ancrage officiel (citations de `02-extraits-bo.md`)

| Prérequis ou automatisme | Source |
|---|---|
| « Poser et effectuer des divisions euclidiennes avec un diviseur à un chiffre » (CM1) | Programme cycle 3, PDF p. 7 (A2) |
| « Diviser un nombre décimal par 10 » (calcul mental CM1) | PDF p. 7 (A2) |
| « Seuls les critères de divisibilité par 2, par 5 et par 10 figurent au programme » (CM1) | PDF p. 5 (A2) |
| « Déterminer si un nombre entier inférieur ou égal à 10 est un diviseur d'un nombre entier donné » (CM2) | PDF p. 9 (A3) |
| « Diviser un nombre décimal par 10, 100 ou 1 000 » ; « Diviser un nombre entier par 4 ou par 8 » (calcul mental CM2) | PDF p. 11 (A3) |
| « Poser et effectuer des divisions décimales avec un dividende entier et un diviseur à un chiffre » ; idem « avec un dividende décimal » (CM2) | PDF p. 11 (A3) |
| Automatismes 6ème : « 1/10 = 0,1 ; 1/100 = 0,01 ; 1/1 000 = 0,001 » ; « procédure de division d'un nombre décimal par 1, par 10, par 100 ou par 1 000 » | PDF p. 13 (A5) |
| « L'élève fait le lien entre division euclidienne et conversion d'unités de durée » | Exemples de réussite 6e, PDF p. 5-6 (B3) |

Référence : « Programme de mathématiques pour le cycle 3 », BOENJS du 17 avril 2025 (numéro du BO à confirmer par le professeur).

Point à confirmer : l'ordre de grandeur d'un produit ou d'un quotient simple (S5, Q4 à Q6) n'est pas cité textuellement dans les extraits CM lus ; il repose ici sur des calculs mentaux CM (arrondir à la centaine, multiplier par 50, diviser des centaines par 6).

---

## Séance 1 : sens de la division euclidienne et vocabulaire

Diaporama : « Questions Flash — Tables et partages ». Lien avec la séance : la découverte « Roses » (95 roses, bouquets de 7 / 7 vases) demande les multiples de 7 et la recherche « combien de fois … dans … ? ».

| N° | Modalité | Durée | Question |
|---|---|---|---|
| 1 | Oral | 50 s | Combien font 7 × 8 ? |
| 2 | Ardoise | 60 s | Combien de fois 6 dans 42 ? |
| 3 | Ardoise | 60 s | 72 ÷ 9 = ? |
| 4 | Ardoise | 70 s | 52,3 ÷ 10 = ? |
| 5 | Ardoise | 80 s | Complète, avec un reste plus petit que 5 : 38 = 5 × … + … |
| 6 | Ardoise | 90 s | On partage 30 bonbons entre 4 enfants. Combien en a chacun ? Combien en reste-t-il ? |

Installation 30 s ; transition « À vos cahiers ! » 40 s. Total : 8 min.

### Corrigé S1

**Q1.** Réponse : **56**.

- Procédure en ligne : 7 × 8 = 7 × 10 − 7 × 2 = 70 − 14 = 56.
- Pourquoi : la découverte s'appuie sur les multiples de 7.
- Erreur attendue : 54 ou 48 (confusion avec 6 × 9 ou 6 × 8).

**Q2.** Réponse : **7 fois**, car 6 × 7 = 42.

- Procédure en ligne : je cherche dans la table de 6 le nombre qui donne 42 : 6 × 7 = 42.
- Pourquoi : c'est la question « combien de fois … dans … ? » (sens quotition), au cœur de la séance.
- Erreur attendue : répondre 36 ou 48 (un multiple voisin au lieu du nombre de fois).

**Q3.** Réponse : **8**, car 9 × 8 = 72.

- Procédure en ligne : 72 ÷ 9, c'est chercher 9 × … = 72 ; 9 × 8 = 72.
- Pourquoi : lien division / multiplication, base de la vérification de la séance.
- Erreur attendue : 7 ou 9 (table de 9 mal sue).

**Q4.** Réponse : **5,23**.

- Procédure en ligne : chaque chiffre prend une valeur 10 fois plus petite : 5 dizaines deviennent 5 unités, 2 unités deviennent 2 dixièmes, 3 dixièmes deviennent 3 centièmes.
- Pourquoi : automatisme entretenu sur toute la séquence (diviser par 10, 100, 1 000).
- Erreur attendue : 45,06 ou 456 (« on ajoute un zéro » ou on déplace la virgule dans le mauvais sens).

**Q5.** Réponse : **38 = 5 × 7 + 3**.

- Procédure en ligne : le plus grand multiple de 5 qui ne dépasse pas 38 est 35 = 5 × 7 ; 38 − 35 = 3.
- Pourquoi : prépare l'égalité dividende = diviseur × quotient + reste institutionnalisée dans la séance.
- Erreur attendue : 38 = 5 × 6 + 8 (égalité juste, mais reste 8 plus grand que 5).

**Q6.** Réponse : **7 bonbons chacun, il en reste 2**.

- Procédure en ligne : 4 × 7 = 28 ; 30 − 28 = 2 ; donc 30 = 4 × 7 + 2.
- Pourquoi : situation de partage (partition) avec reste, jumelle de la découverte.
- Erreur attendue : « 7,5 bonbons » ou « reste 6 » (4 × 6 = 24, reste trop grand).

---

## Séance 2 : technique posée de la division euclidienne

Diaporama : « Questions Flash — Multiples et divisibilité ». Lien avec la séance : la découverte 3 128 ÷ 24 commence par la table des multiples de 24 (Q1, Q2).

| N° | Modalité | Durée | Question |
|---|---|---|---|
| 1 | Oral | 50 s | 24 × 4 = ? |
| 2 | Ardoise | 60 s | 24 × 9 = ? |
| 3 | Ardoise | 80 s | Parmi 135 ; 240 ; 318 ; 407, lesquels sont divisibles par 2 ? par 5 ? par 10 ? |
| 4 | Ardoise | 70 s | 184 ÷ 8 = ? |
| 5 | Ardoise | 60 s | 132 ÷ 4 = ? |
| 6 | Ardoise | 80 s | Entre quels multiples consécutifs de 6 se trouve 45 ? Complète : 45 = 6 × … + … |

Installation 30 s ; transition 50 s. Total : 8 min.

### Corrigé S2

**Q1.** Réponse : **96**.

- Procédure en ligne : 24 × 4 = (24 × 2) × 2 = 48 × 2 = 96.
- Pourquoi : premier calcul de la table des multiples de 24 de la découverte.
- Erreur attendue : 86 (retenue oubliée : 4 × 4 = 16).

**Q2.** Réponse : **216**.

- Procédure en ligne : 24 × 9 = 24 × 10 − 24 = 240 − 24 = 216.
- Pourquoi : dernier multiple utile de la table de 24 ; montre qu'on n'a pas besoin de tout recalculer.
- Erreur attendue : 226 ou 206 (soustraction 240 − 24 mal faite).

**Q3.** Réponse : par 2 : **240 et 318** ; par 5 : **135 et 240** ; par 10 : **240**.

- Procédure en ligne : par 2, chiffre des unités pair ; par 5, chiffre des unités 0 ou 5 ; par 10, chiffre des unités 0.
- Pourquoi : savoir rapidement si une division tombe juste (reste nul).
- Erreur attendue : 407 « divisible par 2 » (on regarde le chiffre des centaines, 4, au lieu du chiffre des unités, 7).

**Q4.** Réponse : **23**.

- Procédure en ligne (décomposition) : 184 = 160 + 24, donc 184 ÷ 8 = 160 ÷ 8 + 24 ÷ 8 = 20 + 3 = 23.
- Pourquoi : la technique posée procède de la même façon, tranche par tranche.
- Erreur attendue : 22 ou 32 (oubli d'une tranche, inversion).

**Q5.** Réponse : **33**.

- Procédure en ligne : diviser par 4, c'est prendre la moitié de la moitié : 132 → 66 → 33.
- Pourquoi : automatisme CM2 « diviser un entier par 4 ou par 8 », utile pour estimer un quotient.
- Erreur attendue : 66 (une seule moitié).

**Q6.** Réponse : **42 < 45 < 48** ; **45 = 6 × 7 + 3**.

- Procédure en ligne : 6 × 7 = 42 et 6 × 8 = 48 ; 45 − 42 = 3.
- Pourquoi : c'est le geste répété à chaque étape de la division posée (« combien de fois 6 dans 45 ? »).
- Erreur attendue : 45 = 6 × 8 − 3 (dépasser puis retirer) ou reste 9.

---

## Séance 3 : division décimale par un entier non nul inférieur à 10

Diaporama : « Questions Flash — Dixièmes et centièmes ». Lien avec la séance : la découverte « Partager 7 € entre 4 » oblige à transformer un reste en dixièmes puis en centièmes.

| N° | Modalité | Durée | Question |
|---|---|---|---|
| 1 | Oral | 50 s | Écris un centième en écriture décimale : $\frac{1}{100}$ = ? |
| 2 | Ardoise | 60 s | 8,3 ÷ 100 = ? |
| 3 | Ardoise | 60 s | 615 ÷ 1 000 = ? |
| 4 | Ardoise | 70 s | 4,8 ÷ 4 = ? |
| 5 | Ardoise | 60 s | 9,6 ÷ 3 = ? |
| 6 | Ardoise | 80 s | 5 ÷ 2 = ? (réponse exacte, avec une virgule) |

Installation 30 s ; trace écrite 70 s. Total : 8 min.

**Trace écrite (rappel de prérequis, en marge du cahier)** : $\frac{1}{10}$ = 0,1 ; $\frac{1}{100}$ = 0,01 ; $\frac{1}{1000}$ = 0,001. Diviser par 10, 100 ou 1 000, c'est donner à chaque chiffre une valeur 10, 100 ou 1 000 fois plus petite.

### Corrigé S3

**Q1.** Réponse : **0,01**.

- Procédure en ligne : un centième, c'est 1 au rang des centièmes : 0,01 (rappel : 0,1 pour un dixième, 0,001 pour un millième).
- Pourquoi : en division décimale, on « convertit » le reste en dixièmes puis en centièmes.
- Erreur attendue : 0,100 ou 0,001.

**Q2.** Réponse : **0,083**.

- Procédure en ligne : 8 unités deviennent 8 centièmes, 3 dixièmes deviennent 3 millièmes : 0,083.
- Pourquoi : automatisme 6ème (PDF p. 13) ; contrôle de la position de la virgule.
- Erreur attendue : 0,83 (division par 10 seulement) ou 830.

**Q3.** Réponse : **0,615**.

- Procédure en ligne : 6 centaines deviennent 6 dixièmes, 1 dizaine 1 centième, 5 unités 5 millièmes.
- Pourquoi : même automatisme, avec un entier.
- Erreur attendue : 6,15 (division par 100).

**Q4.** Réponse : **1,2**.

- Procédure en ligne : 4,8 = 4 unités + 8 dixièmes ; 4 ÷ 4 = 1 et 8 dixièmes ÷ 4 = 2 dixièmes ; vérification 1,2 × 4 = 4,8.
- Pourquoi : c'est exactement ce que fait la division posée au passage de la virgule.
- Erreur attendue : 1,02 ou 12.

**Q5.** Réponse : **3,2**.

- Procédure en ligne : 9 ÷ 3 = 3 et 6 dixièmes ÷ 3 = 2 dixièmes ; vérification 3,2 × 3 = 9,6.
- Pourquoi : division décimale mentale à diviseur à un chiffre (CM2) ; vérification par la multiplication (habitude du professeur).
- Erreur attendue : 3,02.

**Q6.** Réponse : **2,5**.

- Procédure en ligne : 5 unités = 50 dixièmes ; 50 dixièmes ÷ 2 = 25 dixièmes = 2,5 ; vérification 2,5 × 2 = 5.
- Pourquoi : prépare la découverte (7 ÷ 4) : quand il reste 1 unité, on la transforme en 10 dixièmes.
- Erreur attendue : « 2 reste 1 » (réponse euclidienne) ou 2,1 (le reste écrit après la virgule).

---

## Séance 4 : résoudre des problèmes de division

Diaporama : « Questions Flash — Partages et conversions ». Lien avec la séance : la découverte « Le jus d'orange » utilise la conversion L / cL, et la trace écrite interprète le reste (bus).

| N° | Modalité | Durée | Question |
|---|---|---|---|
| 1 | Oral | 50 s | 54 ÷ 6 = ? |
| 2 | Ardoise | 60 s | Complète, avec un reste plus petit que 6 : 47 = 6 × … + … |
| 3 | Ardoise | 80 s | 130 min = … h … min |
| 4 | Ardoise | 60 s | 175 cL = … L |
| 5 | Ardoise | 90 s | 29 élèves s'installent à des tables de 4 places. Combien faut-il de tables pour que tous soient assis ? |
| 6 | Oral | 70 s | On partage 13 € entre 2 personnes. Combien reçoit chacune ? |

Installation 30 s ; transition 40 s. Total : 8 min.

### Corrigé S4

**Q1.** Réponse : **9**, car 6 × 9 = 54.

- Procédure en ligne : 6 × … = 54 ; 6 × 9 = 54.
- Pourquoi : division mentale simple, réflexe du choix de l'opération.
- Erreur attendue : 8 ou 7.

**Q2.** Réponse : **47 = 6 × 7 + 5**.

- Procédure en ligne : 6 × 7 = 42 ≤ 47 < 48 = 6 × 8 ; 47 − 42 = 5.
- Pourquoi : écrire l'égalité avant d'interpréter le reste.
- Erreur attendue : 47 = 6 × 8 − 1 ou 47 = 6 × 6 + 11.

**Q3.** Réponse : **2 h 10 min**.

- Procédure en ligne : 1 h = 60 min ; 130 = 60 × 2 + 10, donc 2 h et 10 min.
- Pourquoi : la conversion de durées est une division euclidienne (B3) ; le reste a un sens (les minutes).
- Erreur attendue : 1 h 30 min (« 130 = 1 et 30 », confusion avec 100 min = 1 h).

**Q4.** Réponse : **1,75 L**.

- Procédure en ligne : 100 cL = 1 L, donc 175 cL = 175 ÷ 100 L = 1,75 L.
- Pourquoi : la découverte (1,5 L, verres de 20 cL) impose ce changement d'unité.
- Erreur attendue : 17,5 L (division par 10) ou 0,175 L.

**Q5.** Réponse : **8 tables**.

- Procédure en ligne : 29 = 4 × 7 + 1 ; 7 tables assoient 28 élèves, il en reste 1 qui a besoin d'une table de plus : 7 + 1 = 8.
- Pourquoi : interpréter le reste (arrondir au-dessus), comme pour les bus de la trace écrite.
- Erreur attendue : 7 tables (on donne le quotient sans lire la question) ou « 7 reste 1 » sans conclusion.

**Q6.** Réponse : **6,50 €**.

- Procédure en ligne : 12 € ÷ 2 = 6 € et 1 € ÷ 2 = 0,50 € ; total 6,50 € ; vérification 6,50 × 2 = 13.
- Pourquoi : ici la part doit être exacte : division décimale, à opposer à la Q5 (réponse entière).
- Erreur attendue : « 6 € et il reste 1 € » (division euclidienne alors que l'euro se partage) ou 6,1 €.

---

## Séance 5 : contrôler par un ordre de grandeur ; bilan

Diaporama : « Questions Flash — Ordres de grandeur ». Lien avec la séance : « Le détective des divisions » repère des quotients faux (zéro oublié, virgule mal placée) sans poser l'opération.

| N° | Modalité | Durée | Question |
|---|---|---|---|
| 1 | Oral | 50 s | 72 ÷ 8 = ? |
| 2 | Ardoise | 60 s | 3 400 ÷ 1 000 = ? |
| 3 | Ardoise | 60 s | Vrai ou faux ? Justifie : 27 ÷ 1 000 = 0,27 |
| 4 | Ardoise | 70 s | Entre quelles centaines consécutives se trouve 487 ? Quelle est la centaine la plus proche ? |
| 5 | Ardoise | 60 s | Donne un ordre de grandeur de 6 × 49. |
| 6 | Ardoise | 70 s | 3 000 ÷ 6 = ? |

Installation 30 s ; trace écrite 80 s. Total : 8 min.

**Trace écrite (rappel de prérequis)** : pour avoir un ordre de grandeur, on remplace un nombre par un nombre proche avec lequel le calcul mental est facile (exemple : 49 ≈ 50).

### Corrigé S5

**Q1.** Réponse : **9**, car 8 × 9 = 72.

- Procédure en ligne : 8 × … = 72 ; 8 × 9 = 72.
- Pourquoi : les tables donnent les quotients « ronds » utilisés pour estimer.
- Erreur attendue : 8 ou 7.

**Q2.** Réponse : **3,4**.

- Procédure en ligne : 3 milliers deviennent 3 unités, 4 centaines deviennent 4 dixièmes : 3,4.
- Pourquoi : automatisme (PDF p. 13) ; la virgule mal placée est une erreur que la séance apprend à détecter.
- Erreur attendue : 34 ou 0,34.

**Q3.** Réponse : **Faux** : 27 ÷ 1 000 = **0,027**.

- Procédure en ligne : 2 dizaines deviennent 2 centièmes, 7 unités 7 millièmes ; ou contrôle : 0,27 × 1 000 = 270, pas 27.
- Pourquoi : justifier par l'opération inverse, comme dans la séance.
- Erreur attendue : « Vrai » (on décale la virgule de deux rangs seulement).

**Q4.** Réponse : **400 < 487 < 500** ; centaine la plus proche : **500**.

- Procédure en ligne : 487 a 4 centaines ; 487 est à 13 de 500 et à 87 de 400.
- Pourquoi : arrondir le dividende est la première étape de l'ordre de grandeur d'un quotient.
- Erreur attendue : 400 (on garde le chiffre des centaines sans regarder les dizaines).

**Q5.** Réponse : **environ 300** (6 × 50 = 300 ; valeur exacte 294).

- Procédure en ligne : 49 ≈ 50 ; 6 × 50 = 300.
- Pourquoi : l'ordre de grandeur sert à contrôler un résultat sans le calculer exactement.
- Erreur attendue : 3 000 (6 × 500) ou recherche du calcul exact.

**Q6.** Réponse : **500**.

- Procédure en ligne : 3 000 = 30 centaines ; 30 centaines ÷ 6 = 5 centaines = 500.
- Pourquoi : c'est le calcul de référence de la méthode de contrôle (exemple : un quotient de 3 180 ÷ 6 est proche de 500, donc il a 3 chiffres).
- Erreur attendue : 50 ou 5 000 (perte d'un rang : la même erreur que le zéro oublié au quotient).

---

## Diaporama (structure commune aux cinq séances)

1. Diapositive titre : « Questions Flash — [thème] — Top chrono, sur l'ardoise ».
2. Pour chaque question : diapositive « Question n » (énoncé seul, gros caractères, minuteur), puis diapositive « Correction n » (réponse, procédure en ligne, vérification si utile).
3. S3 et S5 : diapositive « À retenir » (trace écrite ci-dessus), à recopier en marge du cahier.
4. Diapositive finale : « À vos cahiers ! Chapitre : Les divisions ».

Format .pptx (skill pptx) ou liste dans le Word du cours, **selon le choix du professeur**. Ce fichier sert de source dans les deux cas.

## Phases JSON CreateDocMaths (première phase de chaque séance)

| Séance | duree | mode | support | modalites | contenu | comment |
|---|---|---|---|---|---|---|
| S1 | 8 | a | Diaporama « Questions Flash — Tables et partages » | Ardoise, Q1 à l'oral | 7 × 8 ; combien de fois 6 dans 42 ; 72 ÷ 9 ; 52,3 ÷ 10 ; 38 = 5 × … + … ; 30 bonbons pour 4 | Réactive les tables et la division euclidienne à diviseur à un chiffre (CM1) avant la découverte « Roses » |
| S2 | 8 | a | Diaporama « Questions Flash — Multiples et divisibilité » | Ardoise, Q1 à l'oral | 24 × 4 ; 24 × 9 ; divisibilité par 2, 5, 10 ; 184 ÷ 8 ; 132 ÷ 4 ; 45 = 6 × … + … | Prépare la table des multiples de 24 et le geste « combien de fois … dans … ? » |
| S3 | 8 | a | Diaporama « Questions Flash — Dixièmes et centièmes » | Ardoise, Q1 à l'oral ; rappel écrit en marge | 1/100 ; 8,3 ÷ 100 ; 615 ÷ 1 000 ; 4,8 ÷ 4 ; 9,6 ÷ 3 ; 5 ÷ 2 | Automatismes p. 13 ; transformer un reste en dixièmes avant « Partager 7 € » |
| S4 | 8 | a | Diaporama « Questions Flash — Partages et conversions » | Ardoise, Q1 et Q6 à l'oral | 54 ÷ 6 ; 47 = 6 × … + … ; 130 min ; 175 cL ; 29 élèves, tables de 4 ; 13 € pour 2 | Conversion de durée et de contenance ; reste à interpréter ; réponse entière ou exacte |
| S5 | 8 | a | Diaporama « Questions Flash — Ordres de grandeur » | Ardoise, Q1 à l'oral, Q3 Vrai/Faux justifié ; rappel écrit | 72 ÷ 8 ; 3 400 ÷ 1 000 ; 27 ÷ 1 000 ; 487 entre deux centaines ; 6 × 49 ; 3 000 ÷ 6 | Arrondir et calculer mentalement pour contrôler un quotient |

`mode` = `a` (activité des élèves), valeur observée à confirmer (`references/json-createdocmaths.md`). Durées en chaînes à l'export (« 8 »).

## Auto-contrôle

- Aucune notion nouvelle : diviseurs à un chiffre, ou 10, 100, 1 000, ou 60 (durée) ; critères 2, 5, 10 seulement ; pas de division posée.
- Temps : 8 min par séance (480 s), égal à la durée prévue au plan ; recalculé par code.
- Six questions par séance, difficulté croissante, aucun calcul de l'évaluation repris (contrôlé par code).
- Écart avec le plan : le plan annonçait 5 questions en S1 ; 6 questions tiennent dans les 8 min (fiche agent : 4 à 6). Supprimer la Q6 si la classe est lente.

## Points à valider par le professeur

1. Format : diaporama .pptx ou liste dans le Word du cours.
2. Les deux diaporamas de questions flash existants (séances 1-2 et 3 du dossier de classe) peuvent-ils être marqués « Utile = Oui » et servir de gabarit ?
3. Le chapitre est déjà en cours en classe (`02-bibliotheque.md` § 0) : les séries S1 à S3 ne serviront peut-être que pour une autre classe ou l'an prochain.
4. Modalité Vrai/Faux justifié (S5, Q3) : à confirmer comme habitude.
