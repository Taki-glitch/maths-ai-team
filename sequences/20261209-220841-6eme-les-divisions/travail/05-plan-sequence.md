# Plan de séquence : 6ème, « Les divisions »

Mission 20261209-220841-6eme-les-divisions, étape 5 (plan de séquence, directeur pédagogique).
Entrées : `01-cadrage.md`, `02-extraits-bo.md`, `03-fiche-chapitre.md`, `04-evaluation.md`, fiche `references/programmes/6eme_divisions.md`, `references/style-prof.md`.
Conception à rebours : chaque séance est reliée aux exercices de l'évaluation (`04-evaluation.md`), qui fixent les attendus.

## 1. Cadrage retenu
| Élément | Valeur |
|---|---|
| Niveau, chapitre | 6ème, « Les divisions » (`6eme_divisions`) |
| Séances d'apprentissage | 5 séances de 55 min (durée : hypothèse, à valider par le professeur) |
| Évaluation | **séance 6, hors des 5 séances** (voir § 4) : **à valider par le professeur** |
| Dates | non fournies |
| Hors périmètre de cette mission | tâche complexe, figures, cahier modèle, cahier de textes, feuille de route (cadrage) |

Structure de chaque séance (`style-prof.md`) : questions flash (8 min) → découverte (15 min) → trace écrite (10 min) → entraînement Vert/Bleu/Rouge (17 min) → bilan (5 min, dont consigne du travail à la maison). Total : 55 min. Les durées de découverte et de trace peuvent s'échanger de 2 à 3 min selon la séance (indiqué dans chaque déroulé).

Ordre retenu : division euclidienne (sens, puis technique), division décimale, problèmes (choix de l'opération), contrôle par ordre de grandeur. Ordre à valider par le professeur (cadrage, point 7).

Référence à citer : « Programme de mathématiques pour le cycle 3 », PDF p. 13-14, **BOENJS du 17 avril 2025** (date attestée par le livret d'accompagnement, `02-extraits-bo.md`). Le numéro « n° 15 » n'est attesté dans aucun document lu : **ne pas l'écrire** dans les documents élèves ni dans le JSON tant que le professeur ne l'a pas confirmé.

## 2. Attendus (tirés de l'évaluation) et répartition
| Attendu (fiche chapitre) | Exercice(s) de l'évaluation | Séance(s) |
|---|---|---|
| Nommer dividende, diviseur, quotient, reste | Ex. 1 Q1 | S1 (institutionnalisé), S2 |
| Vérifier : diviseur × quotient + reste = dividende ; reste < diviseur | Ex. 1 Q3, bonus | S1, S2 |
| Division euclidienne posée, diviseur entier inférieur à 100 (zéro au quotient) | Ex. 1 Q2 | S2 (S5 : contrôle) |
| Diviser mentalement par 10, 100, 1 000 | Ex. 2 Q1 | questions flash S1 à S5 (automatisme) |
| Diviser un décimal ou un entier par un entier non nul inférieur à 10 | Ex. 2 Q2, Ex. 4 | S3 |
| Reconnaître une division (partition, quotition), choisir euclidienne ou décimale | Ex. 3, Ex. 4 | S1 (sens), S4 |
| Interpréter le reste, phrase-réponse avec unité | Ex. 3 Q2, critère « Communiquer » | S1, S4 |
| Ordre de grandeur pour détecter un résultat aberrant | Ex. 2 Q3 (et Ex. 1 Q2 a) | S5 (amorcé dès S2 et S3) |
| Représenter (schéma en barre) | Ex. 4 Q1 a | S1, S4 |

Non évalués volontairement (cf. `04-evaluation.md`) : division qui ne s'arrête pas (10 ÷ 3) et lien fraction-quotient. Ils sont **dans** le programme 6ème (source B, `02-extraits-bo.md` B2, B5) mais relèvent ici d'un prolongement (Rouge, S3) ; le sens quotient de la fraction est traité dans le chapitre « Fractions ».

## 3. Plan de séquence
| Séance | Notion unique | Compétences | Durée | Type |
|---|---|---|---|---|
| S1 | Sens de la division euclidienne et vocabulaire (diviseur inférieur à 10, réactivation CM1) | Chercher, Modéliser, Représenter, Communiquer | 55 min | Découverte + institutionnalisation |
| S2 | Technique posée de la division euclidienne, diviseur entier inférieur à 100 | Calculer, Raisonner | 55 min | Technique + entraînement |
| S3 | Division décimale d'un entier ou d'un décimal par un entier non nul inférieur à 10 | Calculer, Raisonner, Chercher (Rouge) | 55 min | Découverte + technique |
| S4 | Résoudre des problèmes de division : partition / quotition, choisir division euclidienne ou décimale | Modéliser, Représenter, Communiquer, Chercher | 55 min | Résolution de problèmes |
| S5 | Contrôler un quotient par un ordre de grandeur ; bilan de séquence | Raisonner, Calculer, Communiquer | 55 min | Contrôle + bilan / révision |
| S6 | Évaluation (`04-evaluation.md`) | les six | 55 min (3 + 50 + 2) | Évaluation sommative, **à valider par le professeur** |

Les six compétences sont toutes travaillées sur la séquence et toutes évaluées.

Toutes les valeurs numériques proposées ci-dessous ont été **recalculées par script** : `05-plan-sequence-verif.py`, sortie `05-plan-sequence-verif.out.txt` (« TOUT EST VERIFIE »). Ce sont des suggestions pour les agents de production, qui doivent eux-mêmes revérifier leurs propres données. **Ne pas reprendre les nombres de l'évaluation** (247 ÷ 9, 4 215 ÷ 7, 1 958 ÷ 23, 350 ÷ 12, 260 ÷ 48, 13,8 ÷ 6, 14,40 ÷ 8, 5,70 ÷ 3, 56,4 ÷ 4, 87,5 ÷ 7, 9 ÷ 4) dans les découvertes, cours ou exercices.

---

### Séance 1 : sens de la division euclidienne et vocabulaire
**Objectifs.** L'élève sait reconnaître qu'un problème de partage (partition) ou de groupement (quotition) relève d'une division ; l'élève sait nommer dividende, diviseur, quotient, reste ; l'élève sait écrire l'égalité dividende = diviseur × quotient + reste et vérifier que le reste est inférieur au diviseur.
**Ancrage.** `02-extraits-bo.md` A4 (sens partition / quotition, PDF p. 13), B3 (« l'élève désigne le dividende, le diviseur, le quotient et le reste » ; « 295 roses = 16 × 18 roses + 7 roses »), A2 (CM1 : diviseur à un chiffre).
**Compétences.** Chercher (procédures personnelles : soustractions itérées, multiples), Modéliser (reconnaître la division), Représenter (schéma de groupements / de partage), Communiquer (vocabulaire).
**Lien évaluation.** Ex. 1 Q1 et Q3, bonus, Ex. 3 (sens quotition), critère « phrase-réponse ».

| Phase | Durée | Déroulé |
|---|---|---|
| Questions flash | 8 min | 5 questions sur ardoise, programme CM : tables dans les deux sens (« combien de fois 7 dans 56 ? »), diviser un décimal par 10 (CM1), division euclidienne mentale à diviseur à un chiffre (« 38 = 5 × … + … »). |
| Découverte | 15 min | Deux problèmes jumeaux, même calcul, deux sens : 95 roses en bouquets de 7 (combien de bouquets ? quotition) et 95 roses réparties dans 7 vases (combien par vase ? partition). Recherche individuelle puis mise en commun des procédures (soustractions, multiples de 7, schéma). 95 = 7 × 13 + 4. |
| Trace écrite | 10 min | **Définition** (division euclidienne, vocabulaire), **propriété admise** (égalité et reste < diviseur), **exemple** (157 = 6 × 26 + 1), **méthode** (vérifier un résultat). Schéma de partage et schéma de groupements en marge. |
| Entraînement | 17 min | Vert : identifier les quatre termes, compléter des égalités, problèmes guidés (« combien de fois … dans … ? ») avec schéma fourni. Bleu : divisions euclidiennes à diviseur inférieur à 10, égalité de vérification, problèmes partition/quotition avec phrase-réponse. Rouge : « quels dividendes donnent un quotient de 13 dans la division par 4 ? » (53 = 4 × 13 + 1 est l'un d'eux), égalités fausses à corriger (reste trop grand). |
| Bilan | 5 min | Questions orales : « Dans 157 = 6 × 26 + 1, qui est le diviseur ? Peut-on avoir un reste de 6 ? ». Maison : 2 exercices Bleu. |

**Commandes aux agents de production.**
- `maths-questions-flash` : diaporama de 5 questions (+ corrigé) sur tables et division par 10.
- `maths-decouverte` : activité « Roses » (deux énoncés jumeaux, coup de pouce : bande des multiples de 7), mise en commun prévue, durée 15 min.
- `maths-cours` : paragraphe 1 du cours (vocabulaire, égalité, reste < diviseur, méthode de vérification), statuts des énoncés, cours à trous avec modération.
- `maths-exercices` : fiche S1 Vert/Bleu/Rouge avec corrigés vérifiés par code.

---

### Séance 2 : technique posée de la division euclidienne (diviseur entier inférieur à 100)
**Objectifs.** L'élève sait poser et effectuer la division euclidienne d'un entier par un entier inférieur à 100 en s'appuyant sur la table des multiples du diviseur ; l'élève sait prévoir le nombre de chiffres du quotient et ne pas oublier un zéro au quotient ; l'élève sait vérifier son résultat.
**Ancrage.** A6 (« Effectuer la division euclidienne d'un nombre entier par un nombre entier inférieur à 100 », PDF p. 14), B3 (« combien de fois peut-on mettre b dans a ? »).
**Compétences.** Calculer (technique), Raisonner (nombre de chiffres du quotient, vérification).
**Lien évaluation.** Ex. 1 Q2 a (zéro au quotient) et Q2 b (diviseur inférieur à 100), Ex. 1 Q3, Ex. 3 Q1 (technique).

| Phase | Durée | Déroulé |
|---|---|---|
| Questions flash | 8 min | Multiples (« 24 × 4 ? », « 24 × 9 ? »), critères de divisibilité par 2, 5, 10 (CM), division d'un entier par 4 ou par 8 (CM2). |
| Découverte | 13 min | 3 128 ÷ 24 : construire la table des multiples de 24 (24, 48, …, 216), poser la division en verbalisant « combien de fois 24 dans 31 ? ». Résultat 3 128 = 24 × 130 + 8 : le zéro final du quotient sert de point d'appui. |
| Trace écrite | 12 min | **Méthode** : poser la division (estimer le nombre de chiffres du quotient, table des multiples, abaisser, ne pas oublier le zéro), **exemple** rédigé 6 345 ÷ 21 = quotient 302, reste 3, **méthode** de vérification. |
| Entraînement | 17 min | Vert : divisions avec table des multiples fournie, gabarit de la potence, nombre de chiffres du quotient donné. Bleu : divisions à diviseur entier inférieur à 100 (ex. 2 047 ÷ 36, 918 ÷ 17), dont une avec zéro au quotient ; égalité de vérification. Rouge : retrouver des chiffres effacés dans une division posée ; repérer et corriger une division où le zéro est oublié. |
| Bilan | 5 min | « Combien de chiffres aura le quotient de 6 345 ÷ 21 ? Pourquoi ? ». Maison : 2 divisions posées + vérification. |

**Commandes.**
- `maths-questions-flash` : multiples, divisibilité par 2, 5, 10, division par 4 ou 8.
- `maths-decouverte` : courte situation-problème « 3 128 ÷ 24 » (découverte guidée de la technique, 13 min), carte coup de pouce = table des multiples.
- `maths-cours` : paragraphe 2 (méthode posée, nombre de chiffres du quotient, zéro au quotient).
- `maths-exercices` : fiche S2 ; tous les diviseurs entiers inférieurs à 100 ; corrigés avec divisions posées.

---

### Séance 3 : division décimale par un entier non nul inférieur à 10
**Objectifs.** L'élève sait diviser un entier ou un décimal par un entier non nul inférieur à 10 en plaçant la virgule au quotient au moment où il abaisse le chiffre des dixièmes ; l'élève sait prolonger la division d'un entier au-delà de la virgule (9 = 9,00) ; l'élève sait vérifier par la multiplication.
**Ancrage.** A6 (« Diviser un nombre décimal par un nombre entier non nul inférieur à 10 »), A3 (CM2 : dividende entier ou décimal, diviseur à un chiffre), B2 (exemples 9 855 ÷ 6 = 1 642,5 ; 986,3 ÷ 5 ; « (a ÷ b) × b = a » ; divisions qui ne s'arrêtent pas, 10 ÷ 3).
**Compétences.** Calculer, Raisonner (vérification, virgule), Chercher (Rouge).
**Lien évaluation.** Ex. 2 Q2 a et b, Ex. 4 (technique), Ex. 2 Q3 b.

| Phase | Durée | Déroulé |
|---|---|---|
| Questions flash | 8 min | Diviser par 10, 100, 1 000 (dont 7,2 ÷ 100 type) ; 1/10 = 0,1 ; division décimale mentale simple (4,8 ÷ 4). |
| Découverte | 15 min | « Partager 7 € entre 4 personnes » : la division euclidienne (7 = 4 × 1 + 3) ne suffit plus ; convertir le reste en dixièmes puis centièmes → 1,75 €. Puis 43,2 ÷ 8 = 5,4 (dividende décimal). |
| Trace écrite | 10 min | **Méthode** (placer la virgule au quotient en abaissant le premier chiffre après la virgule ; ajouter des zéros au dividende), **exemples** 9 855 ÷ 6 = 1 642,5 et 986,3 ÷ 5 = 197,26, **propriété admise** (a ÷ b) × b = a pour vérifier. |
| Entraînement | 17 min | Vert : divisions avec gabarit et virgule pré-placée au dividende, coups de pouce. Bleu : divisions exactes au plus au centième, diviseur entier non nul inférieur à 10, vérification par multiplication. Rouge : 10 ÷ 3, « la division s'arrête-t-elle ? » (constat seulement, non évalué), recherche de dividendes pour obtenir un quotient donné. |
| Bilan | 5 min | « Où place-t-on la virgule ? Comment vérifier 7 ÷ 4 = 1,75 ? ». Maison : 2 divisions + vérification. |

**Commandes.**
- `maths-questions-flash` : division par 10, 100, 1 000 ; 1/10, 1/100, 1/1000 ; 4,8 ÷ 4.
- `maths-decouverte` : activité « Partager 7 € » (prolonger le reste), 15 min.
- `maths-cours` : paragraphe 3 (division décimale), statuts, au plus deux trous par méthode.
- `maths-exercices` : fiche S3 ; **aucun diviseur décimal**, diviseurs entiers non nuls inférieurs à 10 en technique posée ; quotients exacts sauf l'item Rouge 10 ÷ 3 explicitement signalé comme non décimal.

---

### Séance 4 : résoudre des problèmes de division (choisir l'opération)
**Objectifs.** L'élève sait reconnaître une division de partage (valeur d'une part) ou de groupement (nombre de parts) ; l'élève sait choisir entre division euclidienne (réponse entière, reste utile) et division décimale (part exacte) selon la question ; l'élève sait interpréter le reste (arrondir au-dessus si nécessaire) et rédiger une phrase-réponse avec l'unité ; l'élève sait représenter la situation par un schéma en barre.
**Ancrage.** A4 (sens de la division en résolution de problèmes), A6 (« Résoudre des problèmes mettant en jeu des divisions décimales / euclidiennes »), B2 (1,5 L dans 8 verres ; coupon de tissu à 3 € le mètre, 15,60 €), B3 (verres de 20 cL dans 1,25 L ; bus de 45 places pour 536 passagers).
**Compétences.** Modéliser, Représenter, Communiquer, Chercher.
**Lien évaluation.** Ex. 3 Q1 et Q2 (reste interprété), Ex. 4 Q1 (schéma, partition décimale), Ex. 4 Q2 (prix unitaires), critère « Communiquer ».

| Phase | Durée | Déroulé |
|---|---|---|
| Questions flash | 8 min | Divisions euclidiennes mentales à diviseur à un chiffre, conversion de durée simple (minutes en heures et minutes, lien B3), division par 100. |
| Découverte | 15 min | « Le jus d'orange » (B2-B3) : 1,5 L = 150 cL dans 8 verres → 18,75 cL (partition, décimale) ; verres de 20 cL dans 1,25 L = 125 cL → 6 verres pleins, reste 5 cL (quotition, euclidienne). Tri des questions : « quelle division ? quelle réponse ? ». |
| Trace écrite | 10 min | **Méthode** « résoudre un problème de division » : 1. Que partage-t-on, en combien ? ou combien de fois … dans … ? 2. Réponse entière ou exacte ? 3. Que faire du reste ? 4. Phrase-réponse avec unité. **Exemple** : 536 passagers, bus de 45 places : 536 = 45 × 11 + 41, donc 12 bus. |
| Entraînement | 17 min | Vert : problèmes à une étape avec schéma en barre fourni et question « partage ou groupement ? ». Bleu : problèmes de niveau évaluation (reste à interpréter, prix unitaire, longueur d'un morceau ; ex. coupon 15,60 € à 3 € le mètre → 5,2 m). Rouge : comparer deux offres à prix unitaire, problème à deux étapes. |
| Bilan | 5 min | « Pourquoi 12 bus et pas 11 ? ». Maison : 2 problèmes Bleu avec phrase-réponse. |

**Commandes.**
- `maths-questions-flash` : division mentale simple, conversion de durée, division par 100.
- `maths-decouverte` : activité « Le jus d'orange » (tri de questions), cartes coup de pouce schéma en barre.
- `maths-cours` : paragraphe 4 (méthode de résolution, interprétation du reste).
- `maths-exercices` : fiche S4 ; divisions décimales posées : diviseur entier non nul inférieur à 10 ; si un problème impose un diviseur entier au-delà, l'indiquer « calculatrice autorisée » (A4, B2) ou l'éviter ; contextes neutres, **sans prénoms d'élèves de la classe**.

---

### Séance 5 : contrôler par un ordre de grandeur ; bilan de séquence
**Objectifs.** L'élève sait estimer l'ordre de grandeur d'un quotient (arrondir le dividende à un multiple simple du diviseur) ; l'élève sait l'utiliser pour prévoir le nombre de chiffres du quotient et détecter un résultat aberrant (zéro oublié, virgule mal placée) ; l'élève sait faire le bilan de ce qu'il sait faire (fiche « Je sais… »).
**Ancrage.** A4 (« Le recours systématique à un ordre de grandeur lui permet de contrôler le résultat »), A6 (« Contrôler les résultats à l'aide d'ordres de grandeur »).
**Compétences.** Raisonner, Calculer, Communiquer.
**Lien évaluation.** Ex. 2 Q3 a et b (56,4 ÷ 4), Ex. 1 Q2 a (zéro au quotient), révision de l'ensemble (préparation de S6).

| Phase | Durée | Déroulé |
|---|---|---|
| Questions flash | 8 min | Ordre de grandeur simple (encadrer entre deux multiples de 10 ou de 100), tables, division par 1 000. |
| Découverte | 12 min | « Le détective des divisions » : copies fictives (sans nom d'élève) avec résultats faux ou justes : 4 872 ÷ 8 = 69 (vrai : 609), 75,5 ÷ 5 = 1,51 (vrai : 15,1), 63,6 ÷ 6 = 10,6 (juste), 5 628 ÷ 28 = 21 (vrai : 201). Trouver les erreurs sans poser, à l'aide d'un ordre de grandeur. |
| Trace écrite | 8 min | **Méthode** « contrôler un quotient » (ordre de grandeur, nombre de chiffres, vérification par multiplication). **Exemple** : 75,5 ÷ 5 ≈ 75 ÷ 5 = 15. |
| Entraînement / révision | 22 min | Fiche de révision Vert/Bleu/Rouge couvrant S1 à S5 (miroir de la structure de l'évaluation, nombres différents) ; autocorrection partielle. |
| Bilan | 5 min | Fiche « Je sais… » (8 attendus de la fiche chapitre) cochée par l'élève ; consignes pour l'évaluation (divisions posées, calculatrice non autorisée). |

**Commandes.**
- `maths-questions-flash` : ordres de grandeur simples, tables, division par 1 000.
- `maths-decouverte` : activité « Le détective des divisions » (12 min), sans aucun nom d'élève.
- `maths-cours` : paragraphe 5 (méthode de contrôle) + fiche « Je sais… » de fin de chapitre.
- `maths-exercices` : fiche S5 contrôle + fiche de révision (structure de l'évaluation, nombres distincts) avec corrigé.

---

### Séance 6 : évaluation (hors des 5 séances)
Sujet, barème et correction : `04-evaluation.md`, `6eme_Divisions_Evaluation_Sujet_v1.docx`, `6eme_Divisions_Evaluation_Correction_v1.docx`. Phases : installation 3 min, passation 50 min, ramassage 2 min. Pas de questions flash ce jour-là (la passation occupe toute l'heure).

## 4. Place de l'évaluation : choix et justification (à valider par le professeur)
**Choix : séance 6, distincte des 5 séances d'apprentissage.**
1. Le sujet est calibré pour **50 min de passation** (+ 5 min d'installation et de ramassage) : il occupe une séance entière de 55 min ; « en fin de séance 5 » ne laisserait que 5 min, ou obligerait à couper le sujet.
2. La séance 5 (ordre de grandeur, évalué en Ex. 2 Q3) doit être enseignée **avant** l'évaluation, avec un temps de révision et un bilan « Je sais… » (conception à rebours : l'élève connaît les attendus).
3. Le travail à la maison de S5 sert de révision ; laisser au moins un jour entre S5 et S6 est souhaitable.

Alternative si le professeur ne dispose que de 5 créneaux : fusionner S4 et S5 (problèmes + ordre de grandeur, au prix d'un entraînement réduit) et placer l'évaluation en S5. Déconseillé : la séance 4 est la plus dense en modélisation.

## 5. Points de vigilance (fiche `6eme_divisions.md`, `03-fiche-chapitre.md`, `02-extraits-bo.md`)
- **Hors programme 6ème (non listé)** : division par un nombre décimal ; division euclidienne avec un diviseur supérieur ou égal à 100 ; technique posée d'une division décimale par un entier supérieur ou égal à 10 (calculatrice possible dans un problème, B2) ; PGCD, algorithme d'Euclide ; critères de divisibilité autres que 2, 5, 10.
- **Calculatrice** : pas d'usage quotidien (A1) ; aucune dans les exercices de technique.
- **Questions flash** : uniquement des notions vues au CM (A2, A3, A5) ; pas de diviseur supérieur à 9 en question flash, pas de division décimale posée longue.
- **Erreurs fréquentes à faire travailler explicitement** : zéro oublié au quotient (S2, S5), reste supérieur ou égal au diviseur (S1, S2), confusion quotient/reste (S1, S4), virgule mal placée (S3, S5), division dans le mauvais sens (S4).
- **Vocabulaire** : « dividende, diviseur, quotient, reste » vient de la source B (pas du programme lui-même, A10) : citer B3 en ancrage.
- **Rédaction** : écrire « diviseur entier inférieur à 100 » (et non une formulation en nombre de chiffres) pour éviter les faux positifs de `check_hors_programme.py`.
- **BO** : écrire « BOENJS du 17 avril 2025 », sans numéro tant qu'il n'est pas confirmé.

## 6. Ordre de mission pour la suite
| Étape | Agent | Livrable | Dépend de |
|---|---|---|---|
| 6a (parallèle) | `maths-decouverte` | 5 activités (S1 à S5) avec cartes coup de pouce et corrigés | 03, 04, 05 |
| 6b (parallèle) | `maths-cours` | cours complet (§ 1 à 5) + fiche « Je sais… » | 03, 04, 05 |
| 6c (parallèle) | `maths-exercices` | 5 fiches Vert/Bleu/Rouge + fiche de révision, corrigés vérifiés par code | 03, 04, 05 |
| 6d (parallèle) | `maths-questions-flash` | 5 séries de 5 questions (programme CM) + corrigés | 03, 05 |
| 7 | `maths-relecteur` | rapport (exactitude, programme, cohérence éval/cours/exercices, durées) | 04, 6a-6d |
| 8 | directeur pédagogique | arbitrage | 7 |
| 9 | exports : `md_to_docx.py`, `check_hors_programme.py 6eme_divisions`, `maths-createdocmaths` + `validate_seq_json.py` | Word élèves, JSON séquence (6 fiches séances) | 8 |

Entrées à transmettre à chaque agent de production : sa fiche (`references/agents/`), `03-fiche-chapitre.md`, ce plan, les extraits utiles de `02-extraits-bo.md` (A4, A5, A6, B2, B3), la liste des nombres de l'évaluation à ne pas réutiliser (§ 3).

## 7. Critères de livraison
- Script de vérification de chaque agent (calculs, corrigés) : sortie « tout vérifié » ; ce plan : `05-plan-sequence-verif.out.txt` vert.
- `check_hors_programme.py 6eme_divisions` sur chaque Word : code 0, ou alertes examinées une par une (faux positifs documentés, sans modifier le skill).
- `validate_seq_json.py` vert sur le JSON CreateDocMaths.
- Relecture `maths-relecteur` sans point bloquant ; somme des durées = 55 min par séance.
- Chaque séance : notion unique, compétences indiquées, questions flash CM, parcours Vert/Bleu/Rouge, statut des énoncés dans la trace écrite.
- Aucune donnée d'élève ; noms de fichiers conformes (lettres, chiffres, espaces, `.` `_` `-`).
- Points à faire valider par le professeur : durée 55 min ; évaluation en S6 ; ordre des séances ; numéro du BO.
