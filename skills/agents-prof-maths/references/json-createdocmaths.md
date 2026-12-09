# Structure du JSON CreateDocMaths (observée)

Observée sur l'export `sequence_Les_cercles.json` (6ème, 8 séances). À confirmer avec le professeur si CreateDocMaths refuse un import.

## Racine
```
{ "seqs": [ <séquence> ], "seances": [ <séance>, ... ] }
```

## Séquence (`seqs[0]`)
| Champ | Type | Contenu |
|---|---|---|
| id | str | identifiant court (ex. `dm4yoew`) |
| nom | str | « Les cercles » |
| niveau | str | « 6ème » |
| classe | str | « 6ème5 » |
| boRef | str | référence du programme et du BO |
| bo | str | contenus du BO, une ligne par item, commençant par « - » |
| capacites | str | capacités attendues, une par ligne, commençant par « - » |
| cadre | str (Markdown) | volume horaire, domaine, thème, problématique, objectifs généraux, progression |
| reco | str | recommandations didactiques |
| cov | dict | identifiant d'item du BO → `"done"` (couverture) |

## Séance (`seances[i]`)
Champs observés (type) :
- `id` (str), `seq` (id de la séquence), `numero` (int), `nom`, `date` (`AAAA-MM-JJ`), `duree` (minutes ; str ou int, normaliser en str)
- `objectifs`, `prereq`, `tice`, `objFin`, `travail`, `choixProbleme` (Markdown « ## Choix didactiques »), `difficultes`, `supp` (défi ou prolongement), `compTexte` (une ligne par compétence : « - **Chercher** : … »), `choixTravail`
- `comp` : liste parmi Chercher, Modéliser, Représenter, Raisonner, Calculer, Communiquer
- `compEval` : même liste, pour une séance d'évaluation
- `type` : `""` ou `eval` ; `statut` : `prete` ou `faite` ; `tags` : ex. « Géométrie, Séance type » ou « Géométrie, Évaluation » ou « Géométrie, Tâche complexe »
- `activiteTitre`, `activite` (Markdown avec corrections), `trace` (Markdown), `aides`, `evalBilan`, `introS`, `coursS`, `entrS`, `remLabel`, `rem`
- `couv` : liste d'identifiants d'items du BO couverts par la séance
- `imgs` : liste d'images `{u: data-URL base64, w: largeur %, a: alignement, z: taille, l: légende}` → **ne pas générer** (fichier très lourd)
- `maTis` : champ rare, texte libre (observé une fois)
- `phases` : liste de phases (voir ci-dessous)

## Phase
```
{ "duree": "10", "nom": "Questions flash", "contenu": "...", "comment": "...",
  "mode": "a" | "c", "support": "...", "modalites": "..." }
```
- `mode` : deux valeurs observées, `a` et `c` ; ordre de grandeur observé : `a` pour la plupart des phases d'activité des élèves et `c` pour la mise en commun, l'institutionnalisation et le bilan. À confirmer.
- `duree` : minutes, str ou int ; la somme des phases doit égaler `duree` de la séance.
- Phases usuelles au collège : Questions flash → Activité de découverte → Mise en commun et institutionnalisation → Exercices d'entraînement progressifs → Bilan de la séance et devoirs.

## Points d'attention constatés dans l'exemple
- Les séances ne sont pas triées par `numero` dans le fichier : trier avant export.
- `duree` et durées de phases mélangent `int` et `str` : normaliser en chaînes.
- `couv` ne référence pas toujours des clés de `cov` : ne pas supposer que ce sont les mêmes identifiants.
- Le nombre de séances annoncé dans `cadre` peut différer du nombre de séances (évaluation incluse) : vérifier.
