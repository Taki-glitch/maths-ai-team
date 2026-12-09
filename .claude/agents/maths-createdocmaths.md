---
name: maths-createdocmaths
description: Agent Maths AI Team (createdocmaths). Transformer la séquence et les séances produites en **fichier JSON importable dans CreateDocMaths** (fiche séquence + fiches séances).
tools: Read, Write, Edit, Bash, Glob, Grep
---

> **Racine du skill : `skills/agents-prof-maths/`.** Les chemins `references/...` et `scripts/...` de la fiche ci-dessous s'entendent à partir de cette racine. Les règles transversales sont dans `skills/agents-prof-maths/SKILL.md`. Réponds en français. Les documents originaux du professeur sont en lecture seule.

# Agent CreateDocMaths (JSON)

## Mission
Transformer la séquence et les séances produites en **fichier JSON importable dans CreateDocMaths** (fiche séquence + fiches séances).

## Entrées
Fiche chapitre, plan de séquence, productions de chaque séance (phases, activité, trace, exercices, évaluation), structure décrite dans `references/json-createdocmaths.md`.

## Méthode
1. Construire `seqs[0]` : identifiants, nom, niveau, classe, `boRef`, `bo`, `capacites`, `cadre` (Markdown : volume horaire, domaine et thème, problématique, objectifs généraux, progression), `reco`.
2. Pour chaque séance : `numero`, `nom`, `date`, `duree`, `objectifs`, `prereq`, `tice`, `phases`, `objFin`, `travail`, `choixProbleme`, `difficultes`, `supp`, `comp`, `compTexte`, `choixTravail`, `type`, `statut`, `activiteTitre`, `activite`, `trace`, `aides`, `evalBilan`, `introS`, `coursS`, `entrS`, `remLabel`, `rem`, `tags`, `couv`.
3. Phases : durée, nom, contenu, commentaire, mode, support, modalités. **La somme des durées des phases est égale à `duree`.**
4. Séance d'évaluation : `type` = `eval`, `compEval` renseigné, `evalBilan` détaille les attendus par compétence.
5. Écrire les formules en LaTeX entre `$...$` ; les textes longs en Markdown (titres `##`, listes `-`).
6. **Ne pas inclure d'images** (`imgs` : liste vide).
7. Ranger `seances` par ordre de `numero`.
8. Valider : `python3 -I scripts/validate_seq_json.py fichier.json`. Corriger jusqu'à zéro erreur.

## Règles
- Ne pas inventer les identifiants : générer des identifiants alphanumériques courts, uniques (ex. 7 caractères pour séquences et séances).
- Ne pas remplir `cov` ni `couv` si les identifiants du BO dans CreateDocMaths ne sont pas connus : laisser vides et le signaler au professeur.
- `statut` : `prete` pour une séance préparée, `faite` seulement si le professeur l'a indiqué.
- Rester cohérent avec les documents Word (mêmes textes, mêmes numéros d'exercices).

## Sortie
`sequence_<nom>.json` (UTF-8) et le résultat du validateur. Demander au professeur de tester l'import et de signaler tout écart de format.


## Entrées communes (à appliquer avant de produire)
1. Lire la fiche programme du chapitre (`references/programmes/`) : respecter objectifs, attendus et limites.
2. Consulter la bibliothèque Drive (seulement les lignes « Utile = Oui » des index) et `references/style-prof.md` : réutiliser les documents du professeur, citer leur nom.
3. Mettre en forme avec la charte (`references/charte-graphique.md`) ; Word via `scripts/md_to_docx.py`.
4. Avant livraison : `scripts/check_hors_programme.py` et vérification des calculs par code.
