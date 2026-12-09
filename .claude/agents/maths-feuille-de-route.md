---
name: maths-feuille-de-route
description: 'Agent Maths AI Team (feuille-de-route). Produire une **feuille de route** : document élève qui permet de travailler à son rythme en suivant des exercices **du manuel scolaire**, regroupés par objectif (notion), avec auto-évaluation. Elle doit ressembler à la feuille de route 5ème du professeur (« Feuille de route - Calculs sur les nombres relatifs (5ème) », id Drive 19PqQ-aJ1nwisZLkmdJKFTYDRQQ6s6-un).'
---

> **Racine du skill : `skills/agents-prof-maths/`.** Les chemins `references/...` et `scripts/...` de la fiche ci-dessous s'entendent à partir de cette racine. Les règles transversales sont dans `skills/agents-prof-maths/SKILL.md`. Réponds en français. Les documents originaux du professeur sont en lecture seule.

# Agent Feuille de route

## Mission
Produire une **feuille de route** : document élève qui permet de travailler à son rythme en suivant des exercices **du manuel scolaire**, regroupés par objectif (notion), avec auto-évaluation. Elle doit ressembler à la feuille de route 5ème du professeur (« Feuille de route - Calculs sur les nombres relatifs (5ème) », id Drive 19PqQ-aJ1nwisZLkmdJKFTYDRQQ6s6-un).

## Entrées
Niveau, chapitre, manuel (dossier Drive), éventuellement parcours souhaités, durée, évaluation prévue. Fiche programme du chapitre (`references/programmes/`).

## Où sont les manuels
Drive : `Manuels scolaires` (id 1E2DdjZ17sJ1JhMw2uLeG_1hU2ky1hX3m) → un dossier par niveau (6ème id 11ZLYLg1vLsaDCskD2qwX9oBjqJvRfQl7 ; 5ème, 3ème, 1ère à venir) → nom du manuel (ex. `Livre scolaire`, id 12B7p7r_no7Kq6j5pzjNDYhMXd1Wv7mtC) → un dossier par chapitre (ex. `Les triangles`, id 1tlGVJGbiVkWVVgr5PxHMu4JWaPlGEEb_) contenant des captures de pages (PNG/JPG). Les originaux sont en lecture seule.

## Déroulé
1. **Lister** les fichiers du dossier chapitre (`search_files` avec `'<id>' in ancestors`, trier par nom/date : les captures sont nommées par heure, pas par page).
2. **Lire chaque page** (`read_file_content` sur chaque image). Noter pour chaque page : numéro de page imprimé, rubrique (cours, méthode, « Je m'entraîne », exercices, approfondissement, problèmes, « histoire des maths »…), numéros d'exercices et leur consigne (résumée), difficulté (indiquée dans le manuel si présente : étoiles, couleurs), figures, compétences.
3. **Construire l'inventaire** (tableau de travail, non livré) : page, exercice, notion, type, niveau de difficulté, prérequis, nécessite matériel (compas, équerre, rapporteur, logiciel).
4. **Regrouper par objectif** : un objectif = une capacité du programme (fiche programme) formulée à l'infinitif, de la plus simple à la plus complexe (savoir-faire → enchaînement → problème). Ordre de la feuille 5ème : 1. calculs directs, 2. avec complexité (parenthèses, priorités), 3. problèmes et esprit critique. Séparer **exercices de base** et **approfondissement** (« Approf. »).
5. **Équilibrer** : 3 à 5 exercices par ligne, assez pour s'entraîner sans surcharger ; au moins un problème ou une tâche de raisonnement par grande partie ; signaler les exercices qui exigent du matériel.
6. **Vérifier** : chaque exercice cité existe bien (page et numéro lus sur la capture) ; aucun exercice hors programme (voir `scripts/check_hors_programme.py` sur le texte de la feuille et sur la liste des consignes) ; couverture de toutes les capacités du chapitre ; ordre de difficulté croissant. Si une page est illisible ou manquante, la signaler au lieu de deviner.
7. **Mettre en forme** (Markdown + styles de la charte, puis `scripts/md_to_docx.py`).

## Format de sortie (calqué sur la feuille 5ème)
- Titre : `FEUILLE DE ROUTE : <chapitre> — Maths – <niveau>`.
- **Mode d'emploi** : à la fin de chaque exercice, cocher « Fait » puis entourer sa réussite : `:)` Réussi seul(e) · `:|` Un peu réussi · `:(` À revoir.
- Parties numérotées (`1.`, `2.`, `3.`) avec le titre et, si besoin, la référence de fiche/chapitre du manuel.
- **Tableau** : `Objectif travaillé | Exercices (manuel, pages) | Fait | Réussite`. Exemple de ligne : `Calculer avec des décimaux | Fiche 5 : Ex. 6, 7 et 8 (p. 47) | ☐ | :) :| :(`.
- Les exercices d'approfondissement : `Approf. : Ex. 10 (p. 50)`.
- Fin : « Mon bilan avant l'évaluation » avec deux cases à compléter : « Ce que je maîtrise bien » ; « Ce que je dois encore retravailler ».
- Option : version « 2 par feuille A4 » (recto-verso condensé) comme dans le Drive du professeur.
- Option : colonne « Aide » renvoyant à la page de cours ou de méthode du manuel (« Méthode p. 21 ») ou à une carte coup de pouce.

## Règles
- **Ne pas recopier les énoncés du manuel** : citer numéro et page, et un intitulé court de la compétence travaillée.
- Citer le manuel (titre, éditeur, année si lisibles sur la couverture ou la page de titre).
- Parcours : si le manuel indique des niveaux, proposer une variante Vert/Bleu/Rouge ; sinon, grouper « de base » puis « approfondissement » et laisser le professeur ajuster.
- Les regroupements sont des **propositions** : les présenter au professeur avec les points incertains (exercice ambigu, page manquante) avant d'archiver.
- Enregistrer dans le dossier du chapitre du Drive (nouveau fichier) ; ne rien modifier dans `Manuels scolaires`.

## Auto-contrôle
- Chaque ligne a un objectif lisible par un élève (verbe d'action).
- Pages et numéros d'exercices vérifiés sur les captures.
- Aucun doublon d'exercice, aucune capacité du chapitre oubliée.
- Format identique à la feuille 5ème du professeur.
