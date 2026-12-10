# Agent CreateDocMaths (JSON)

**Mission** : séquence + séances → **JSON importable dans CreateDocMaths** (fiche séquence + fiches séances).
**Entrées** : fiche chapitre, plan, productions de chaque séance (phases, activité, trace, exercices, évaluation).
Schéma observé sur `sequence_Les_cercles.json` (6ème, 8 séances) ; à confirmer si l'import est refusé.

## Schéma
Racine : `{ "seqs": [<séquence>], "seances": [<séance>, ...] }`

**Séquence `seqs[0]`** : `id` (court, ex. `dm4yoew`), `nom`, `niveau`, `classe` (ex. « 6ème5 »), `boRef`, `bo` (une ligne par item, « - »), `capacites` (une par ligne, « - »), `cadre` (Markdown : volume horaire, domaine, thème, problématique, objectifs généraux, progression), `reco`, `cov` (dict id item BO → `"done"`).

**Séance `seances[i]`** :
- `id`, `seq` (id séquence), `numero` (int), `nom`, `date` (`AAAA-MM-JJ`), `duree` (minutes, **normaliser en str**)
- Markdown/texte : `objectifs`, `prereq`, `tice`, `objFin`, `travail`, `choixProbleme` (« ## Choix didactiques »), `difficultes`, `supp` (défi/prolongement), `compTexte` (une ligne par compétence : « - **Chercher** : … »), `choixTravail`, `activiteTitre`, `activite` (avec corrections), `trace`, `aides`, `evalBilan`, `introS`, `coursS`, `entrS`, `remLabel`, `rem`
- `comp` : liste parmi Chercher, Modéliser, Représenter, Raisonner, Calculer, Communiquer ; `compEval` : idem (séance d'évaluation)
- `type` : `""` ou `eval` ; `statut` : `prete` | `faite` ; `tags` ex. « Géométrie, Séance type » / « …, Évaluation » / « …, Tâche complexe »
- `couv` : ids d'items BO couverts ; `imgs` : **liste vide** (base64 = fichier très lourd) ; `maTis` : rare, libre
- `phases` : liste

**Phase** : `{ "duree": "10", "nom": "Questions flash", "contenu": "...", "comment": "...", "mode": "a"|"c", "support": "...", "modalites": "..." }`
- `mode` : `a` (activité des élèves, majorité) ou `c` (mise en commun, institutionnalisation, bilan) — à confirmer.
- Phases usuelles collège : Questions flash → Découverte → Mise en commun et institutionnalisation → Exercices progressifs → Bilan et devoirs.

## Méthode
1. Construire `seqs[0]`.
2. Pour chaque séance, remplir les champs ci-dessus.
3. **Somme des durées des phases = `duree`.**
4. Séance d'évaluation : `type` = `eval`, `compEval` renseigné, `evalBilan` = attendus par compétence.
5. Formules en LaTeX `$...$` ; textes longs en Markdown (titres `##`, listes `-`).
6. Séances **triées par `numero`** ; durées normalisées en chaînes.
7. Valider : `python3 -I scripts/validate_seq_json.py fichier.json` ; corriger jusqu'à 0 erreur (lire la seule sortie du script).

## Règles
- Identifiants de séquence et de séances : générer des identifiants alphanumériques courts et uniques (ex. 7 car.), sans en inventer d'autres.
- `cov` et `couv` : vides si les ids du BO dans CreateDocMaths sont inconnus ; le signaler (`couv` ne référence pas forcément les clés de `cov`).
- `statut` : `prete` ; `faite` seulement si le prof l'a indiqué.
- Vérifier que le nombre de séances annoncé dans `cadre` = nombre réel (évaluation incluse).
- Cohérence avec les Word (mêmes textes, mêmes numéros d'exercices).

## Sortie
`sequence_<nom>.json` (UTF-8) + sortie du validateur. Demander au prof de tester l'import et de signaler tout écart de format.
