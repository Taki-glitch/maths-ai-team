# Fiche chapitre : Les divisions

Mission 20261209-220841-6eme-les-divisions, étape 3 (agent Programme / BO).

> **Statut des sources.** Le Drive (dont `Cycle 3/Programme de Maths 6ème.pdf`) n'est pas lisible depuis l'outillage de cette étape. Cette fiche s'appuie **exclusivement** sur les fiches du dépôt (`references/programmes/6eme_divisions.md`, `00-principes.md`, `hors_programme.json`, `niveaux.md`) et sur le cadrage (`01-cadrage.md`). Toute citation ou page du BO porte la mention **« à vérifier sur le PDF du programme »** tant qu'elle n'a pas été confrontée à l'extrait de l'étape bibliothèque. Aucune autre référence n'est citée.

- **Niveau / classe** : 6ème (cycle 3).
- **Domaine et thème (BO)** : Nombres et calculs, rubrique « Sixième — Les nombres entiers et décimaux » (intitulé repris de la fiche du dépôt ; à vérifier sur le PDF du programme).
- **Référence du programme** : programme de mathématiques du cycle 3, classe de 6ème, `Cycle 3/Programme de Maths 6ème.pdf`, p. 13 (sens de la division, automatismes) et p. 14 (objectifs d'apprentissage). Version : la séquence « Les cercles » du professeur cite le **BOENJS n°15 du 17 avril 2025** ; date et numéro **non confirmés** dans le PDF, à vérifier sur le PDF du programme avant toute citation dans un document élève ou dans CreateDocMaths.
- **Nombre de séances et durées** : 5 séances de 55 min (hypothèse du cadrage ; 75 min possible selon `niveaux.md`). Dates non fournies. Place de l'évaluation à faire valider par le professeur.

## Extraits du BO

Les formulations ci-dessous sont celles de la fiche du dépôt, qui reformule ou cite le programme ; elles sont toutes **à vérifier sur le PDF du programme** (mot à mot et pagination).

### Contenus (p. 13, à vérifier sur le PDF du programme)
- Deux sens de la division à mobiliser en résolution de problèmes : **partition** (chercher la valeur d'une part) et **quotition** (chercher le nombre de parts égales).
- Technique posée (euclidienne et décimale) travaillée « dans des cas simples précisés dans le programme » ; au-delà, la calculatrice est possible.
- Automatismes 6ème : diviser un décimal par 1, 10, 100, 1 000 ; relations 1/10 = 0,1 ; 1/100 = 0,01 ; 1/1000 = 0,001. Les automatismes ne portent que sur des notions déjà vues au cours moyen.

### Capacités attendues (objectifs d'apprentissage 6ème, p. 14, à vérifier sur le PDF du programme)
- Effectuer la division euclidienne d'un nombre entier par un nombre entier **inférieur à 100**.
- Résoudre des problèmes mettant en jeu des divisions euclidiennes.
- Diviser un nombre décimal par un nombre entier non nul **inférieur à 10**.
- Résoudre des problèmes mettant en jeu des divisions décimales.
- Contrôler les résultats à l'aide d'ordres de grandeur.

### Limites explicites du programme (non listé en 6ème)
Selon la règle d'or de `00-principes.md`, ce qui n'apparaît ni dans les objectifs, ni dans les attendus, ni dans les automatismes est classé « non listé » :
- Division par un **nombre décimal** (le diviseur reste un entier : inférieur à 10 pour la division décimale).
- Division euclidienne avec un diviseur supérieur ou égal à 100 (cadre 6ème : diviseur inférieur à 100).
- Division décimale avec un diviseur entier supérieur ou égal à 10 en technique posée (au-delà du cadre « inférieur à 10 » : calculatrice possible).
- PGCD, algorithme d'Euclide.
- Critères de divisibilité par 3 ou par 9 (cycle 3 : 2, 5 et 10 uniquement).
- Calculatrice : pas d'usage quotidien en cycle 3 ; seulement pour une tâche précise (calculs hors du cadre de la technique posée) ou selon les besoins d'élèves (`00-principes.md`).
- **Points non tranchés par la fiche du dépôt (à vérifier sur le PDF du programme)** : la recherche d'un quotient décimal approché (division « qui ne s'arrête pas », par exemple 10 ÷ 3) et l'écriture de l'égalité euclidienne a = b × q + r avec r < b comme attendu formel. Proposition : les travailler comme outils de contrôle et de vocabulaire, sans en faire un attendu d'évaluation tant que le texte n'est pas confirmé.

Note technique pour le relecteur : le motif de `hors_programme.json` sur les diviseurs « à deux chiffres » produira des faux positifs, car un diviseur inférieur à 100 est **dans** le programme. Rédiger « diviseur inférieur à 100 ». Les mentions de la présente section « Limites » déclencheront aussi `check_hors_programme.py` : occurrences attendues, à ne pas corriger.

## Compétences travaillées

D'après la fiche du dépôt (calculer, modéliser, raisonner, communiquer) et `00-principes.md` (six compétences, document « Les six compétences des programmes de mathématiques », mai 2023 ; document non consulté directement, observables à vérifier).

| Compétence | Capacités concernées | Moment de la séquence |
|---|---|---|
| **Chercher** | Problèmes de partage, de groupement ; découvrir la technique à partir de procédures personnelles (soustractions ou additions itérées, essais de multiples) | Activités de découverte (séances 1 et 3), exercices Rouge |
| **Modéliser** | Reconnaître qu'un problème relève de la division ; distinguer partition et quotition ; choisir entre division euclidienne (réponse entière, reste utile) et division décimale | Problèmes (séances 2 et 4), évaluation partie « approfondissement » |
| **Représenter** | Schéma de partage, schéma en barres, tableau des multiples du diviseur ; passer de l'écriture a ÷ b à l'écriture fractionnaire a/b (lien fraction-quotient) | Découvertes, institutionnalisation, séance 5 |
| **Raisonner** | Contrôler par un ordre de grandeur ; vérifier par la multiplication (b × q + r = a, reste inférieur au diviseur) ; interpréter le reste dans le contexte (arrondir au-dessus ou en dessous) | Toutes les séances (contrôle systématique), bilans |
| **Calculer** | Technique posée (euclidienne, diviseur inférieur à 100 ; décimale, diviseur entier inférieur à 10) ; calcul mental (tables, division par 10, 100, 1 000) | Questions flash, exercices Vert et Bleu |
| **Communiquer** | Vocabulaire dividende, diviseur, quotient, reste ; phrase-réponse avec unité ; rédiger la vérification | Institutionnalisation, évaluation (Communiquer sur 2 points, `niveaux.md`) |

## Prérequis

### Notions des classes précédentes (fiche du dépôt, rubrique « Prérequis (cours moyen) » ; pages du programme du cycle 3 non relevées, à vérifier sur le PDF du programme)
- **CM1** : poser et effectuer des divisions euclidiennes avec un diviseur à un chiffre.
- **CM2** : divisions décimales avec dividende entier ou décimal et diviseur à un chiffre.
- **Cours moyen** : multiples et diviseurs ; critères de divisibilité par 2, 5 et 10 uniquement.
- **Tables de multiplication** (répertoire multiplicatif).
- Numération décimale (valeur des chiffres, rang des dixièmes, centièmes) : nécessaire pour placer la virgule ; prérequis déduit, non listé tel quel dans la fiche.

### Automatismes pour questions flash (notions vues au cours moyen uniquement)
Conformément à la fiche (« les automatismes ne portent que sur des notions déjà vues au cours moyen »), les questions flash se limitent à :
- tables de multiplication, dans les deux sens (7 × 8 = ? ; combien de fois 7 dans 56 ? ; 56 ÷ 8 = ?) ;
- diviser un nombre entier ou décimal par 10, 100, 1 000 (et par 1) ;
- relations 1/10 = 0,1 ; 1/100 = 0,01 ; 1/1000 = 0,001 ;
- multiples et critères de divisibilité par 2, 5, 10 ;
- division euclidienne mentale simple avec diviseur à un chiffre (« 38 = 5 × … + … ») ;
- division décimale mentale simple avec diviseur à un chiffre (9 ÷ 2 ; 4,8 ÷ 4) ;
- ordre de grandeur d'un produit ou d'un quotient simple (encadrer entre deux multiples de 10 ou de 100).

Les deux derniers items s'appuient sur les prérequis CM1/CM2 de la fiche ; leur présence dans la liste officielle des automatismes de CM2 n'est pas confirmée (à vérifier sur le PDF du programme). Exclure des questions flash les notions nouvelles de 6ème (diviseur à deux chiffres, division décimale posée longue).

### Outils
- Papier-crayon pour la technique posée ; ardoise pour les questions flash.
- Calculatrice : ponctuelle, pour vérifier ou pour les calculs hors du cadre de la technique posée ; jamais pour les exercices de technique.
- Pas de tableur ni de géométrie dynamique nécessaires.

## Repères de progressivité (proposition, ordre du cadrage à valider)
1. **Séance 1** : sens de la division euclidienne (quotition, partition) avec diviseur à un chiffre (réactivation CM1) ; vocabulaire ; égalité de contrôle et reste inférieur au diviseur.
2. **Séance 2** : technique posée avec diviseur inférieur à 100 (deux chiffres), appui sur la table des multiples du diviseur ; problèmes et interprétation du reste.
3. **Séance 3** : division décimale d'un entier par un entier inférieur à 10 (prolonger au-delà de la virgule, réactivation CM2), puis d'un décimal par un entier inférieur à 10.
4. **Séance 4** : problèmes de division décimale (prix unitaire, partage de longueurs, de masses) ; choix euclidienne ou décimale selon la question posée.
5. **Séance 5** : ordre de grandeur et contrôle ; lien fraction et quotient (a/b est le nombre qui multiplié par b donne a) ; bilan.
L'évaluation (dans la séance 5 ou sur une 6e séance) reste à fixer avec le professeur.

## Difficultés et erreurs fréquentes
Source : fiche du dépôt (« erreurs fréquentes usuelles »). Les ressources Éduscol de calcul (`ra16c2c3mathcalc…`) n'ont pas été consultées : à compléter avec l'extrait de l'étape bibliothèque.
- **Oubli d'un zéro au quotient** (ex. 4 215 ÷ 7 : quotient 62 au lieu de 602). Remède : estimer d'abord le nombre de chiffres du quotient, contrôler par ordre de grandeur.
- **Reste supérieur ou égal au diviseur** : on pouvait mettre une part de plus. Remède : vérification systématique « reste < diviseur ».
- **Confusion quotient et reste**, notamment dans la réponse au problème. Remède : faire nommer chaque nombre, phrase-réponse.
- **Virgule mal placée** dans la division décimale (virgule non posée au quotient au moment où l'on abaisse le chiffre des dixièmes). Remède : ordre de grandeur, vérification par multiplication.
- **Division effectuée dans le mauvais sens** (b ÷ a au lieu de a ÷ b), surtout quand le dividende est plus petit que le diviseur ou dans les problèmes. Remède : identifier ce qu'on partage et en combien, ou ce qu'on cherche à mesurer.
- Difficultés de **modélisation** (déduites des deux sens de la division, p. 13 à vérifier) : ne pas reconnaître la quotition comme une division ; mal interpréter le reste (ex. nombre de bus nécessaires : arrondir au-dessus).

## Vocabulaire et notations à institutionnaliser
- **Dividende, diviseur, quotient, reste** (fiche du dépôt).
- Division euclidienne ; division décimale ; quotient entier ; quotient décimal.
- Égalité de contrôle : dividende = diviseur × quotient + reste, avec reste < diviseur (formulation proposée ; statut d'attendu à vérifier sur le PDF du programme).
- Notation a ÷ b ; lien avec l'écriture fractionnaire a/b (fraction comme quotient, chapitre fractions de 6ème).
- Multiple, diviseur, « est divisible par » (critères par 2, 5, 10).
- Ordre de grandeur, valeur approchée (sans formalisme).

## Attendus de fin de séquence (ce que l'élève sait faire)
Chaque attendu est vérifiable dans une évaluation écrite.
- L'élève sait **effectuer en la posant la division euclidienne** d'un entier par un entier inférieur à 100, et donner le quotient et le reste.
- L'élève sait **vérifier un résultat** de division euclidienne par la multiplication (diviseur × quotient + reste = dividende) et en contrôlant que le reste est inférieur au diviseur.
- L'élève sait **nommer** dividende, diviseur, quotient et reste dans une division donnée.
- L'élève sait **diviser un nombre décimal (ou un entier) par un entier non nul inférieur à 10**, en plaçant correctement la virgule au quotient.
- L'élève sait **reconnaître qu'un problème relève d'une division** (partage en parts égales ou recherche du nombre de parts) et choisir entre division euclidienne et décimale selon la question.
- L'élève sait **interpréter le reste** dans le contexte d'un problème et rédiger une phrase-réponse avec l'unité.
- L'élève sait **estimer un ordre de grandeur** d'un quotient et s'en servir pour détecter un résultat aberrant (zéro oublié, virgule mal placée).
- L'élève sait **diviser mentalement** un nombre décimal par 10, 100, 1 000 (automatisme).

## Liens avec les autres chapitres
- **Avant** : tables et multiplication, numération décimale (CM et début de 6ème) ; division euclidienne et décimale avec diviseur à un chiffre (CM1, CM2).
- **Après / en parallèle** : fractions (fraction comme quotient, 6ème) ; proportionnalité (prix unitaire, retour à l'unité) ; grandeurs et mesures (partages, conversions).

## Champs préparés pour le JSON CreateDocMaths
- `boRef` : « Programme de mathématiques du cycle 3, classe de 6ème : Nombres et calculs, les nombres entiers et décimaux, p. 13-14 (BOENJS n°15 du 17 avril 2025, date à vérifier sur le PDF du programme) »
- `bo` :
```
- Deux sens de la division : partition (valeur d'une part) et quotition (nombre de parts égales)
- Technique posée de la division euclidienne et de la division décimale dans les cas simples du programme ; au-delà, calculatrice
- Automatismes : diviser un décimal par 1, 10, 100, 1 000 ; 1/10 = 0,1 ; 1/100 = 0,01 ; 1/1000 = 0,001
```
- `capacites` :
```
- Effectuer la division euclidienne d'un nombre entier par un nombre entier inférieur à 100
- Résoudre des problèmes mettant en jeu des divisions euclidiennes
- Diviser un nombre décimal par un nombre entier non nul inférieur à 10
- Résoudre des problèmes mettant en jeu des divisions décimales
- Contrôler les résultats à l'aide d'ordres de grandeur
```

## Points à confirmer (professeur ou extrait bibliothèque)
1. Date et numéro du BO dans `Cycle 3/Programme de Maths 6ème.pdf` (BOENJS n°15 du 17 avril 2025 ?) et pagination p. 13-14.
2. Formulation exacte des cinq objectifs et du passage sur les sens de la division (citations de moins de 15 mots à reprendre de l'extrait).
3. Statut du quotient décimal approché et de l'égalité euclidienne écrite.
4. Liste officielle des automatismes de CM2 portant sur la division.
5. Erreurs fréquentes et exemples des ressources Éduscol `ra16c2c3mathcalc…`.

## Sources utilisées
- `skills/agents-prof-maths/references/programmes/6eme_divisions.md` (renvoie à `Cycle 3/Programme de Maths 6ème.pdf`, p. 13 et p. 14 : PDF non consulté, à vérifier).
- `skills/agents-prof-maths/references/programmes/00-principes.md` (six compétences, automatismes, calculatrice, règle d'or).
- `skills/agents-prof-maths/references/programmes/hors_programme.json` (clé `6eme_divisions`).
- `skills/agents-prof-maths/references/niveaux.md` (séquence et séance types, documents sources 6ème).
- `skills/agents-prof-maths/references/json-createdocmaths.md` (champs `boRef`, `bo`, `capacites`).
- `workspace/20261209-220841-6eme-les-divisions/01-cadrage.md`.
- Documents cités mais **non trouvés / non consultés** dans cette étape : programme cycle 3 (PDF), ressources Éduscol `ra16c…` calcul, document « Les six compétences » (mai 2023), `livret d'accompagnement maths 6e`. Demande : transmettre l'extrait de l'étape bibliothèque pour confrontation.
