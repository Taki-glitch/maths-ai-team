# Relecture qualité : 6ème, « Les divisions »

Mission 20261209-220841-6eme-les-divisions, étape « relecture » (fiche `references/agents/09-relecteur.md`). Relecteur indépendant, n'ayant pas participé à la production. Aucune production n'a été modifiée.

## 1. Contrôles effectués

| Contrôle | Résultat |
|---|---|
| Scripts `*-verif.py` relancés (`python3 -I`) : 04, 05, 06, 07, 08, 09 | code 0, « TOUT EST VERIFIE » ; sorties identiques aux fichiers `*.out.txt` livrés |
| Recalcul indépendant (script du relecteur, hors dépôt) | 69 divisions euclidiennes (égalité + reste < diviseur) et 62 divisions décimales / par 10, 100, 1 000 : **0 erreur**. Échantillon pris dans les corrigés en prose (étapes de divisions posées relues à la main : 4 215 ÷ 7, 6 345 ÷ 21, 9 855 ÷ 6, 986,3 ÷ 5, 150 ÷ 8, 5 730 ÷ 56, 3 253 ÷ 16, 6 573 ÷ 32, 1 729 ÷ 62, 2 683 ÷ 38, 104,5 ÷ 5, 2,64 ÷ 8, 9,30 ÷ 6, 1 000 ÷ 34…). Énigmes : S2 R1 (seule solution 1 814 = 34 × 53 + 12) et S4 R3 (seule solution 61) confirmées par recherche exhaustive. |
| Barème évaluation | 2 + 5 + 5 + 4 + 4 = 20 ; sous-totaux Ex. 1 (1 + 1,5 + 1,5 + 1), Ex. 2 (1,5 + 1 + 1 + 1 + 0,5), Ex. 3 (1,5 + 2,5), Ex. 4 (0,5 + 1 + 2,5) exacts ; en-têtes [5], [5], [4], [4] cohérents avec le barème (md et Word) |
| Durées | Plan : S1 à S5 = 55 min chacune, S6 = 3 + 50 + 2 = 55. Découvertes : 15, 13, 15, 15, 12 min = durées du plan (sous-phases sommées). Flash : 480 s par séance. Exercices : 15 à 17 min par parcours (S1-S4), 18 à 22 min (S5) |
| `check_hors_programme.py 6eme_divisions` | code 0 sur 04, 06, 07, 08, 08-corriges, 09 et les deux .docx. Code 1 sur `05-plan-sequence.md` : 3 alertes (« diviseur décimal », « PGCD », « algorithme d'Euclide ») toutes dans des consignes de vigilance (faux positifs, document professeur) |
| Cadre du programme | Euclidienne : tous les diviseurs entiers < 100 (max 62). Décimale posée : diviseurs entiers non nuls < 10. Aucun diviseur décimal, ni PGCD, ni critère par 3 ou 9 (seul le critère par 5, S5 R3). Divisions qui ne s'arrêtent pas : uniquement en Remarque du cours et en Rouge (constat), conforme à B2 |
| Six compétences | toutes travaillées et toutes évaluées (tableau récapitulatif de l'évaluation) |
| Différenciation | V/B/R dans chaque séance, coups de pouce Vert, relances Rouge ; Bleu S5 = miroir de l'évaluation |
| Données d'élèves | aucune (contextes neutres, copies fictives sans nom, champs Nom/Prénom vides) |
| Citations BO | conformes aux extraits `02-extraits-bo.md` (A2, A4, A5, A6, B2, B3) ; « BOENJS du 17 avril 2025 » sans numéro dans toutes les productions ; police du sujet Word : Calibri (sans empattement) |

### Préparation de chaque question de l'évaluation
| Évaluation | Préparé par |
|---|---|
| Ex. 1 Q1 vocabulaire | cours § I ; exercices S1 V1, B1 ; S5 V3, B1 |
| Ex. 1 Q2 a (zéro au quotient), Q2 b (diviseur 23) | cours § II ; S2 V3, B3, B4, R2, M1 ; S5 B1 |
| Ex. 1 Q3 vérification + « reste possible » | cours § I méthode ; S2 B4 ; S5 B1.3 |
| Ex. 2 Q1 ÷ 10, 100, 1 000 | questions flash S1, S3, S5 ; S5 B2.1 (pas de paragraphe de cours, voir point S3) |
| Ex. 2 Q2 (87,5 ÷ 7 ; 9 ÷ 4) | cours § III ; S3 V1, V2, B1 |
| Ex. 2 Q3 ordre de grandeur | découverte S5 ; cours § V ; S5 V2, B2.3 |
| Ex. 3 Q1, Q2 (reste interprété) | découverte S4 ; cours § IV ; S4 V3, B2, B3, M2 ; S5 B3 |
| Ex. 4 Q1 schéma + partition décimale | S4 V1 ; S5 B4.1 |
| Ex. 4 Q2 prix unitaires | S4 B4, R1 ; S5 B4.2 |
| Bonus | S1 R1, R3 ; S5 R3 |

Conclusion : chaque question de l'évaluation est préparée, au niveau Bleu.

## 2. Problèmes relevés

### BLOQUANT

**B1. Une question de l'évaluation est donnée telle quelle en questions flash.**
- Fichier : `09-questions-flash.md`, séance 1, ligne 43 : « | 4 | Ardoise | 70 s | 45,6 ÷ 10 = ? | » (et corrigé Q4 l. 69-73, tableau JSON l. 326).
- Problème : c'est exactement `04-evaluation.md`, Ex. 2 Q1 a (« a) 45,6 ÷ 10 »). L'auto-contrôle affirme « aucun calcul de l'évaluation repris (contrôlé par code) » : faux. Cause : la liste d'exclusion du plan (`05-plan-sequence.md` § 3, l. 49) oublie les trois calculs de l'Ex. 2 Q1 (45,6 ÷ 10 ; 7,2 ÷ 100 ; 318 ÷ 1 000), donc le script ne les cherche pas.
- Correction proposée : remplacer par « 52,3 ÷ 10 = ? » (réponse 5,23 ; procédure : 5 dizaines → 5 unités, 2 unités → 2 dixièmes, 3 dixièmes → 3 centièmes ; erreur attendue 52,03 ou 523). Ajouter 45,6 ÷ 10, 7,2 ÷ 100, 318 ÷ 1 000 à la liste d'exclusion du plan (§ 3) et du script `09-questions-flash-verif.py`, puis relancer.

### À CORRIGER

**C1. Pas de plan B en cas de retard** (fiche relecteur, contrôle 5).
- Fichier : `05-plan-sequence.md`, déroulés S1 à S5. Seule l'alternative « 5 créneaux » (§ 4) et « supprimer la Q6 » (flash) existent.
- Correction : ajouter sous chaque tableau une ligne « Plan B (retard) », par exemple : S1 : découverte limitée au problème A, problème B traité en mise en commun ; S2 : trace écrite sans l'exemple d'erreur, Bleu réduit à B1 et B3 ; S3 : question 6 de la découverte faite en exemple de cours ; S4 : questions C et D de la découverte supprimées ; S5 : Bleu B4 à la maison (déjà prévu).

**C2. En-tête de l'Ex. 1 incohérent avec le barème.**
- Fichier : `04-evaluation.md` l. 30 (et Word sujet) : « Exercice 1 — Division euclidienne [5 points] — Calculer ». Le barème (l. 110-112) évalue aussi Communiquer (Q1) et Raisonner (Q3, 1 pt).
- Correction : « Exercice 1 — Division euclidienne [5 points] — Calculer, Raisonner, Communiquer » ; régénérer les deux .docx.

**C3. Vocabulaire non harmonisé : « regroupement ».**
- Fichier : `04-evaluation.md` l. 61 : « Exercice 3 — Problèmes de partage et de regroupement ». Partout ailleurs (cours, exercices, découverte) : « groupement ». De plus, les deux questions de l'Ex. 3 sont des groupements (quotition), aucune n'est un partage.
- Correction : « Exercice 3 — Problèmes de groupement (division euclidienne) [4 points] » ; régénérer le Word.

**C4. Méthode de division décimale contredite par la remarque qui suit.**
- Fichier : `07-cours.md` l. 159 : « … et je continue jusqu'à obtenir un reste [nul] ». La Remarque l. 202 dit que certaines divisions ne s'arrêtent jamais.
- Correction : « … et je continue jusqu'à obtenir un reste nul (ou jusqu'à la précision demandée si la division ne s'arrête pas) ». Garder le mot à trou « nul ».

**C5. Remarque du cours : référence fausse et nombres de l'évaluation.**
- Fichier : `07-cours.md` l. 93 : « Par exemple $84 = 7 \times 12 + 0$ … (vocabulaire déjà vu dans le chapitre) ».
- Problèmes : (a) multiple, diviseur, divisible n'ont pas été vus dans ce chapitre mais au cours moyen ; (b) 7 × 12 = 84 est la base du bonus de l'évaluation (quotient 12 dans la division par 7).
- Correction : « Par exemple $63 = 7 \times 9 + 0$, donc $63 = 7 \times 9$ : 63 est un multiple de 7, 7 est un diviseur de 63, 63 est divisible par 7 (vocabulaire vu à l'école primaire). »

**C6. Exercice identique à un exemple du cours.**
- Fichier : `08-exercices.md` l. 368 (S4 B1) : « Un tissu est vendu 3 € le mètre. Une couturière a payé 15,60 €. » = `07-cours.md` § IV, Exemple 2 (l. 236-240), mêmes nombres et même réponse.
- Correction : « Un tissu est vendu 4 € le mètre. Une couturière a payé 18,80 €. » (18,8 ÷ 4 = 4,7 ; vérification 4 × 4,7 = 18,8) ; mettre à jour le corrigé (l. 366-370 : 18 : 4 fois 4, reste 2 ; virgule, 28 : 7 fois 4 ; *La couturière a acheté 4,7 m de tissu.* ; erreur 18,80 × 4 = 75,20) et `08-exercices-verif.py`.

**C7. Coup de pouce trompeur (S5 V1).**
- Fichier : `08-exercices.md` l. 433 : « 2 893 est proche de 2 700 et 31 est proche de 30 » ; corrigé l. 444 : « c) 2 700 ÷ 30 = 90 ». 2 893 n'est pas « proche » de 2 700 (écart 193 ; 2 900 ou 3 000 le sont davantage).
- Correction : « 2 893 est proche de 3 000 et 31 est proche de 30 : 3 000 ÷ 30 = 100. Choisis la proposition la plus proche. » ; corrigé c) : « 3 000 ÷ 30 = 100 : la proposition la plus proche est **90** (valeur exacte : quotient 93, reste 10) ». Variante : « 31 × 90 = 2 790 est proche de 2 893 ».

**C8. Erreur attendue incohérente (flash S2 Q3).**
- Fichier : `09-questions-flash.md` l. 122 : « 135 « divisible par 2 » (on regarde le premier chiffre au lieu du chiffre des unités) ». Le premier chiffre de 135 est 1, impair : cette erreur ne conduit pas à ce résultat.
- Correction : « 407 « divisible par 2 » (on regarde le chiffre des centaines, 4, au lieu du chiffre des unités, 7) ».

**C9. Source non consultée citée.**
- Fichier : `09-questions-flash.md` l. 126 : « Procédure en ligne (Éduscol, décomposition) ». La fiche chapitre (l. 88) indique que les ressources Éduscol de calcul n'ont pas été consultées.
- Correction : supprimer « Éduscol, » : « Procédure en ligne (décomposition) ».

**C10. Affirmation inexacte dans le corrigé des exercices.**
- Fichier : `08-exercices-corriges.md` l. 61 : « Chaque capacité est travaillée au moins une fois dans chacun des trois parcours. » L'automatisme ÷ 10, 100, 1 000 n'apparaît qu'en Bleu (S5 B2.1) ; aucun exercice Vert ne le travaille.
- Correction : ajouter en S5 Vert un item « Calcule sans poser : 38,4 ÷ 10 ; 6,1 ÷ 100 ; 452 ÷ 1 000 » (3,84 ; 0,061 ; 0,452) ou nuancer la phrase (« … sauf l'automatisme ÷ 10, 100, 1 000, travaillé en questions flash pour tous »).

**C11. Numéro de BO encore présent dans la fiche chapitre (risque à l'export JSON).**
- Fichier : `03-fiche-chapitre.md` l. 120 (champ `boRef`) : « (BOENJS n°15 du 17 avril 2025, date à vérifier …) ».
- Correction : l'agent CreateDocMaths doit utiliser « Programme de mathématiques pour le cycle 3, classe de 6ème : Nombres et calculs, les nombres entiers et décimaux, PDF p. 13-14 (BOENJS du 17 avril 2025) », sans numéro (conforme à `05-plan-sequence.md` l. 20 et `02-extraits-bo.md`).

### Suggestions mineures (non bloquantes)
- `07-cours.md` l. 142 : titre « Diviser un nombre décimal par un nombre entier inférieur à 10 » → ajouter « non nul » (comme dans la méthode et le programme).
- `08-exercices.md` l. 50-52 (S1 V3) : la barre montre déjà 7 cartons, ce qui donne la réponse à b) ; laisser le nombre de cases vide (« … cartons »).
- `05-plan-sequence.md` l. 49 : compléter la liste « Ne pas reprendre les nombres de l'évaluation » avec 7 × 12 = 84 (bonus) et les calculs de l'Ex. 2 Q1 (voir B1).

### À SOUMETTRE AU PROFESSEUR
1. Place de l'évaluation en S6 (hors des 5 séances), durée 55 min et ordre des séances (déjà signalés par le plan).
2. Numéro du BO (« n° 15 ») : non attesté ; ne citer que la date tant qu'il n'est pas confirmé.
3. Découverte S4 « Le jus d'orange » : reprend l'exemple officiel 1,5 L / 8 verres alors que la classe a déjà fait l'activité du manuel 1,5 L / 6 verres. Garder ou changer les nombres ?
4. Grille « Communiquer » de l'évaluation, critère 3 « Je ne fais aucune faute d'étourderie » : relève peu de la compétence Communiquer ; garder ?
5. Évaluation Ex. 2 Q3 a : la correction accepte « 4 × 1,41 = 5,64 », qui est une vérification et non un ordre de grandeur, alors que la consigne impose un ordre de grandeur. Accorder tous les points ?
6. Pas de paragraphe de cours sur la division par 10, 100, 1 000 (seulement les rappels de flash S3 et la fiche « Je sais… ») alors que l'Ex. 2 Q1 l'évalue (1,5 pt) : ajouter un encadré « À retenir » au cours ?
7. Séance 5 : la fiche Bleu « miroir du contrôle » (contenu d'une évaluation de 50 min) est prévue en 22 min, B4 pouvant passer à la maison : ambitieux pour une classe de 6ème.
8. Chapitre déjà commencé en classe (`02-bibliotheque.md` § 0) : quelles séances utiliser réellement ?

## 3. Ce qui n'a pas pu être vérifié
- Les PDF du programme et des « Exemples de réussite » n'ont pas été relus : la conformité des citations est contrôlée par rapport à `02-extraits-bo.md` seulement.
- Les observables du document « Les six compétences » (mai 2023) : non consultés (déjà signalé par les agents).
- Absence de copie d'un manuel : vérifiée uniquement par les déclarations des agents et par le contrôle de doublons de `08-exercices-verif.py` (exercices n° 27 à 51) ; les manuels eux-mêmes n'ont pas été relus.
- Rendu Word des documents autres que l'évaluation (cours, exercices, découvertes, flash) : non encore produits, donc non contrôlés (styles, police, aération).
- Le contrôle hors programme par mots-clés ne remplace pas la lecture ; la lecture intégrale des sept productions a été faite.

## 4. Verdict
**Un point BLOQUANT (B1) et onze points À CORRIGER (C1 à C11).** Aucune erreur de calcul n'a été trouvée. Après correction, relancer `09-questions-flash-verif.py`, `08-exercices-verif.py`, `check_hors_programme.py 6eme_divisions` sur les fichiers modifiés, régénérer les deux .docx de l'évaluation, puis faire relire.

## Suites données par l'orchestrateur (2026-12-10)
- B1 corrigé : flash S1 Q4 devient 52,3 ÷ 10 = 5,23 (énoncé, réponse, procédure, tableau JSON, script).
- C2, C3 corrigés dans 04-evaluation.md (en-tête Ex. 1 ; « Problèmes de groupement »). Les .docx de l'évaluation sont régénérés à l'étape Word.
- C4, C5 corrigés dans 07-cours.md (précision demandée ; 63 = 7 × 9) et dans 07-cours-verif.py.
- C6 corrigé : S4 B1 = 4 € le mètre, 18,80 €, 4,7 m (énoncé, corrigé, script).
- C7 corrigé : coup de pouce S5 V1 et corrigé (3 000 ÷ 30 = 100, proposition la plus proche 90).
- C8, C9 corrigés dans 09-questions-flash.md (407 ; mention Éduscol retirée).
- C10 : phrase nuancée dans 08-exercices-corriges.md.
- C11 : traité à l'export JSON (« BOENJS du 17 avril 2025 », sans numéro).
- C1 (plan B par séance) : non traité, soumis au professeur.
- Scripts relancés après corrections : 04, 07, 08, 09 « TOUT EST VERIFIE ».
