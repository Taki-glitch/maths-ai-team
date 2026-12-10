# Cadrage — 6ème — Les divisions

Mission : 20261209-220841-6eme-les-divisions — Étape 1 (cadrage), directeur pédagogique.

## 1. Identification
| Élément | Valeur retenue |
|---|---|
| Niveau | 6ème (cycle 3) |
| Chapitre | Les divisions |
| chapitre_id | `6eme_divisions` (fiche `references/programmes/6eme_divisions.md`, clé de `hors_programme.json`) |
| Séances | 5 (séquence type collège, `niveaux.md`) |
| Durée | 55 min par séance (hypothèse : la fiche programme ne précise pas de durée ; `niveaux.md` admet 55 ou 75 min) |
| Dates | non fournies |
| Productions exclues | tâche complexe, figures, cahier modèle, cahier de textes, feuille de route |

Structure de chaque séance (`niveaux.md`, `style-prof.md`) : questions flash → activité de découverte → institutionnalisation → exercices progressifs Vert/Bleu/Rouge → bilan → travail à la maison.

## 2. Notions visées (fiche programme du dépôt uniquement)
Objectifs d'apprentissage 6ème (fiche, « p. 14 » du programme cycle 3) :
1. Effectuer la division euclidienne d'un nombre entier par un nombre entier **inférieur à 100**.
2. Résoudre des problèmes mettant en jeu des divisions euclidiennes.
3. Diviser un nombre décimal par un nombre entier non nul **inférieur à 10**.
4. Résoudre des problèmes mettant en jeu des divisions décimales.
5. Contrôler les résultats à l'aide d'ordres de grandeur.

Sens de la division (fiche, « p. 13 ») : division **partition** (valeur d'une part) et **quotition** (nombre de parts). Technique posée dans les cas simples du programme ; au-delà, calculatrice possible.

Vocabulaire : dividende, diviseur, quotient, reste (compétence « communiquer » de la fiche).

Liens (fiche) : fraction comme quotient (6ème) ; proportionnalité, grandeurs et mesures (partages, prix unitaires, conversions).

## 3. Prérequis (cours moyen, d'après la fiche)
- CM1 : division euclidienne posée avec diviseur à un chiffre.
- CM2 : division décimale, dividende entier ou décimal, diviseur à un chiffre.
- Critères de divisibilité par 2, 5 et 10 uniquement.
- Tables de multiplication.

Questions flash (automatismes 6ème de la fiche, notions vues au CM) : diviser un décimal par 1, 10, 100, 1 000 ; 1/10 = 0,1 ; 1/100 = 0,01 ; 1/1000 = 0,001 ; tables de multiplication.

## 4. Limites (non listé en 6ème) et vigilance
- Interdit : diviseur décimal ; division euclidienne avec diviseur ≥ 100 ; PGCD, algorithme d'Euclide ; critères de divisibilité par 3 ou 9.
- Calculatrice : pas d'usage quotidien en cycle 3 (`00-principes.md`).
- Erreurs fréquentes à traiter (fiche) : zéro oublié au quotient, reste ≥ diviseur, confusion quotient/reste, virgule mal placée, division dans le mauvais sens.
- Point technique : dans `hors_programme.json`, le motif `diviseur (de|à) (deux|2|…) chiffres` signale aussi les diviseurs à deux chiffres, qui sont pourtant **dans** le programme (< 100). Attendez-vous à des faux positifs de `check_hors_programme.py` : il faudra les examiner un par un, sans modifier le skill. Conseil de rédaction : écrire « diviseur inférieur à 100 ».

## 5. Compétences dominantes (fiche)
Calculer (technique posée, calcul mental), modéliser (choisir la division, partition ou quotition), raisonner (ordre de grandeur, vérification par multiplication), communiquer (vocabulaire). Chercher et représenter : à placer dans les problèmes et les découvertes (schémas de partage).

## 6. Agents à mobiliser (ordre indicatif)
1. `maths-bibliotheque` : Drive du chapitre (vide hormis fichiers TEST_), dossier 6ème et `Cycle 3/` (programme, ressources Éduscol `ra16c…` calcul) ; extraits du BO avec la page et la date.
2. `maths-programme-bo` → fiche chapitre (dépend de 1).
3. `maths-evaluation` → sujet, barème par compétence (Communiquer /2), correction (dépend de 2).
4. Plan de séquence (directeur, étape 5) (dépend de 2 et 3).
5. En parallèle, après 4 : `maths-decouverte`, `maths-cours`, `maths-exercices` (Vert/Bleu/Rouge et corrigés), `maths-questions-flash`.
6. `maths-relecteur` (dépend de 3 et 5), puis arbitrage par le directeur.
7. Exports : `md_to_docx.py`, `check_hors_programme.py 6eme_divisions`, `maths-createdocmaths` + `validate_seq_json.py`.
Non mobilisés : tâche complexe, figures, cahier modèle, cahier de textes, feuille de route.

## 7. Points à faire valider par le professeur
- Durée des séances : 55 min (ou 75 min ?) ; dates.
- Place de l'évaluation : sur une 6ème séance ou dans la séance 5 ?
- Ordre souhaité : division euclidienne puis décimale (ordre proposé) ?
- Diviseurs à deux chiffres pour la division euclidienne : jusqu'où aller dans la technique posée (fiche : < 100) ?
- Mention du BO à citer : la fiche renvoie au BOENJS n°15 du 17 avril 2025, cité par la séquence « Les cercles », **à vérifier dans le PDF** avant toute citation.
- Le dossier du chapitre ne contient pas de documents de cours : confirmer qu'il n'existe aucun support antérieur à réutiliser (ailleurs dans le Drive 6ème).

## 8. Sources
- `skills/agents-prof-maths/SKILL.md`
- `skills/agents-prof-maths/references/niveaux.md`
- `skills/agents-prof-maths/references/style-prof.md`
- `skills/agents-prof-maths/references/programmes/00-principes.md`
- `skills/agents-prof-maths/references/programmes/6eme_divisions.md` (source primaire indiquée : `Cycle 3/Programme de Maths 6ème.pdf`, p. 13-14 : **non encore consulté directement**)
- `skills/agents-prof-maths/references/programmes/hors_programme.json` (clé `6eme_divisions`)
- Drive : `Maths/6ème/Chapitre_Divisions` (id 1H5L9fRD5z2qp4elVlgw_Dk2U3qzkBVEz) : sous-dossiers vides et fichiers TEST_ uniquement.
