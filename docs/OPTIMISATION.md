# Optimisation du coût en tokens : skill `agents-prof-maths-eco`

Le skill d'origine (`skills/agents-prof-maths/`, `agents-prof-maths.skill`) n'est **pas modifié**. La version allégée est à côté : `skills/agents-prof-maths-eco/`, archive `agents-prof-maths-eco.skill` (`python3 -I tools/build_eco_skill.py`).

## 1. Mesure (`python3 -I tools/mesure_poids.py <dossier_skill> [--detail]`)
Estimation à 3,5 caractères par token (approximative, pas un décompte exact). Fichiers réellement lus selon la tâche :

| Parcours | Original | Éco | Écart |
|---|---|---|---|
| Séquence complète 6ème (mode complet) | ~19 200 | ~14 400 | −25 % |
| Un seul cours | ~4 000 | ~3 900 | −3 % |
| Cahier de textes seul | ~2 700 | ~2 700 | ≈ 0 |
| Export JSON CreateDocMaths seul | ~3 800 | ~3 300 | −13 % |
| **Mode essentiel** (cours + exercices + évaluation) | ~19 200 (complet d'origine) | ~8 900 | −53 % |

Pour les petites tâches, l'économie a disparu : la procédure de dépôt sur le Drive, absente de l'original, est lue à chaque tâche et compense le reste. Ces chiffres ne comptent que les instructions lues ; le texte produit par les agents pèse bien plus (voir « Constat honnête »).

**Constat honnête** : le skill d'origine était déjà raisonnable (SKILL.md ≈ 2 200 tokens). Le poids statique n'est donc qu'une partie de la consommation. Le reste vient du travail lui-même : texte généré (cours, exercices, évaluation), scripts de vérification écrits à chaque étape, agents lancés en parallèle (chacun relit sa fiche, la fiche chapitre, le plan…), longueur du fil de conversation, modèle et réflexion étendue.

## 2. Ce qui change dans la version éco
- **A. Chargement à la demande** : `SKILL.md` = règles + table de routage « étape → fichiers à lire », lecture en un seul appel parallèle, aucune lecture préventive. Le bloc « Entrées communes » recopié à la fin de 13 fiches est écrit **une seule fois** dans `SKILL.md`.
- **B. Fusions utiles seulement** (fichiers lus ensemble) : `fiche-chapitre.md` → dans `01-programme-bo.md` ; `json-createdocmaths.md` → dans `10-createdocmaths.md` ; `bibliotheque-drive.md` + ids Drive de `SKILL.md` → dans `13-bibliotheque.md`. Pas de fusion de `charte-graphique` / `style-prof` : ils ne servent pas aux mêmes étapes. Style télégraphique partout. Doublon supprimé : limites de la quadratique (déjà dans `programmes/1ere_modelisation_quadratique.md`).
- **C. Scripts** : `check_hors_programme.py`, `validate_seq_json.py`, `md_to_docx.py` copiés **à l'identique** (test de hash). Règle explicite : ne jamais ouvrir `hors_programme.json` ni les scripts, seulement lire leur sortie. `build_reference_docx.py` (outil de développement) n'est pas dans le paquet éco.
- Le schéma JSON reste lisible par Claude (il en a besoin pour écrire le fichier), mais il est compact et placé dans la fiche qui l'utilise.

## 2 ter. Modes essentiel / complet
- **Choix par chapitre** : le prof dit « essentiel » ou « complet » (sinon une seule question ; sans réponse : essentiel).
- **Essentiel** : fiche chapitre courte (≤ 5 000 car.), plan court, évaluation, cours, exercices Vert/Bleu/Rouge avec corrigés, relecture ciblée. Budgets dans `references/mode-essentiel.md`, lu seulement dans ce mode.
- **Ajouts à la carte** : `+découverte` `+flash` `+tâche` `+figures` `+json` `+cahier` `+cdt` `+feuille`.
- **Complet** : comportement d'avant, inchangé.
- Le mode essentiel réduit surtout le **texte produit** (moins de documents, tailles plafonnées, corrigés sans recopier les énoncés). Le gain réel n'est pas mesuré : à comparer sur un chapitre.

## 2 bis. Charte graphique v2 et dépôt sur le Drive
- **Charte v2** : `assets/reference.docx` régénéré par `python3 tools/build_reference_docx_eco.py` (réutilise les fonctions du script du professeur, sans le modifier). Mêmes noms de styles : le Markdown des agents ne change pas. Titre sans aplat, interlignage 1,08, parcours en teinte claire + barre, tableaux aérés, pied « Page N / M ». Coût : environ +1 page sur un cours de 6 pages.
- **Dépôt Drive** : la procédure est dans `SKILL.md` (dossier du chapitre, sous-dossiers `01_` à `10_`, dépôt .docx sans conversion, nouveaux fichiers seulement).

## 3. Habitudes d'usage (D), hors dépôt
- **1 tâche = 1 conversation**, à condition que l'état vive dans des fichiers : fiche chapitre, plan de séquence, JSON dans le dossier du chapitre du Drive. Chaque nouvelle conversation relit ces fichiers, pas l'historique.
- **Modèle** : Sonnet pour exécuter les étapes cadrées (cours, exercices, cahier de textes, exports) ; Opus éventuellement pour la conception de la progression.
- **Réflexion étendue** : désactivée pour la mise en forme (`10-createdocmaths`, `12-cahier-de-textes`), conservée pour la conception et la relecture.

## 4. Non fait volontairement
- `.claude/agents/` (sous-agents générés depuis les fiches **originales**) n'est pas régénéré depuis l'éco : à décider après essai réel.
- Pas de lien `.claude/skills/agents-prof-maths-eco` : deux skills aux descriptions voisines risquent de se concurrencer. Installer **un seul** des deux à la fois pour comparer.
- Aucune validation sur une séquence réelle avec la version éco : voir `docs/STATUS.md`.
