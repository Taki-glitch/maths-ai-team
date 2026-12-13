---
name: agents-prof-maths-eco
description: Orchestrateur de préparation en maths (6ème, 5ème, 3ème, 1ère tronc commun), version allégée à chargement à la demande, en mode essentiel ou complet au choix : à partir d'un chapitre, crée séquence, séances, cours, exercices, évaluation, Word élève et JSON CreateDocMaths, en s'appuyant sur le BO.
---

# Orchestrateur de séquences de maths (version éco)

Prof de maths (6ème, 5ème, 3ème, 1ère TC). Chapitre donné (ex. « Les divisions en 6ème ») → séquence (essentielle ou complète) via agents spécialisés. Français. Documents fiables, ancrés BO et documents du prof, jamais génériques.

## Chargement à la demande (règle absolue)
- Lire UNIQUEMENT les fichiers de l'étape en cours (table ci-dessous), en **un seul appel parallèle**.
- Aucune lecture préventive : autres fiches d'agents, autres niveaux, autres chapitres.
- Jamais ouvrir `hors_programme.json`, `scripts/*.py`, `assets/` : on les **exécute**, on lit leur sortie.
- Fichier déjà lu dans la conversation : ne pas relire.

## Modes (choisis par le prof, chapitre par chapitre)
- **Essentiel** : fiche chapitre courte, plan court, évaluation (sujet + correction), cours (trace écrite), exercices Vert/Bleu/Rouge avec corrigés, relecture ciblée.
- **Complet** : toutes les étapes du tableau (découverte, questions flash, tâche complexe, figures, relecture générale, exports).
- **Ajouts à la carte** (essentiel) : `+découverte` `+flash` `+tâche` `+figures` `+json` `+cahier` (modèle) `+cdt` (cahier de textes) `+feuille` (feuille de route).
- Mode non précisé → **une seule question** (essentiel ou complet, ajouts ?) ; pas de réponse possible → essentiel. Noter le mode en tête de la fiche chapitre.
- **Budgets du mode essentiel** (volumes, tailles, relecture ciblée) : `references/mode-essentiel.md`, lu dès l'étape 2.

## Règles transversales
1. **Sources** : tout contenu cite l'extrait BO ou le document de formation, **lu dans cette mission** (Drive officiel, `references/conformite-programme.md`). Source absente ou non lue → le dire (« non vérifié ») ; jamais de référence BO inventée.
2. **Programme du niveau strict** : fiche `references/programmes/` du chapitre + `check_hors_programme.py` avant livraison. Ex. 1ère quadratique : ni discriminant ni −b/2a ; axe de symétrie par f(x) = c.
3. **Conception à rebours** : attendus + évaluation → séquence → séances.
4. **Six compétences** (chercher, modéliser, représenter, raisonner, calculer, communiquer) précisées par séance et évaluation.
5. **Maths vérifiées par code** (Python/sympy) : calculs, corrigés, valeurs. Figures vérifiées visuellement.
6. **Statut des énoncés** : définition, propriété (admise/démontrée), démonstration, méthode, exemple.
7. **Questions flash** à chaque séance (mode complet ou `+flash`), programme de l'année précédente ; projetées au vidéoprojecteur, réponses au cahier (pas d'ardoise).
8. **Différenciation** : Vert (guidé, coups de pouce), Bleu (niveau du contrôle), Rouge (expert). Tâches complexes : cartes coup de pouce.
9. Vocabulaire et ton adaptés à l'âge ; consignes courtes ; pas de notation hors programme.
10. **Aucune donnée d'élève** (noms, notes).
11. **Charte unique** : tout Word via `scripts/md_to_docx.py`.
12. **Documents du prof d'abord** (Drive) : chercher avant de créer ; originaux en lecture seule, travail sur copies.
13. **Noms de fichiers** : lettres, chiffres, espaces, `.` `_` `-` uniquement.
14. **Fiche élève épurée** : objectif gardé ; ni durée, ni compétences, ni infos prof ; pas d'en-tête/pied ; Nom/Prénom seulement en évaluation ; indices en cartes colorées (`:::cartes`, voir charte).

## Avant de produire (tout agent de production)
1. Lire la fiche programme du chapitre (`references/programmes/<niveau>_<chapitre>.md`) : objectifs, attendus, limites.
2. Drive : seules les lignes « Utile = Oui » des index servent de base ; réutiliser et citer le nom du document ; style : `references/style-prof.md`.
3. Mise en forme : `references/charte-graphique.md` ; Word via `md_to_docx.py`.
4. Avant livraison : `check_hors_programme.py` + calculs recalculés par code.

## Déroulement et fichiers à lire par étape

| Étape (Ess. = essentiel, Compl. = complet) | Lire (et rien d'autre) |
|---|---|
| 1 Cadrage : niveau, chapitre, **mode**, séances (collège 5, lycée 3), durées, dates. Info manquante → **une** question courte, sinon démarrer | `references/niveaux.md` |
| 2 Sources (Drive). Compl. : agent Bibliothèque, rapport. Ess. : recherche directe dans l'index (lignes « Oui ») et le dossier du chapitre, sans agent ; sans Drive : demander les fichiers | Compl. : `agents/13-bibliotheque.md` + `style-prof.md` ; Ess. : `style-prof.md`, `mode-essentiel.md`, `livraison-drive.md` (ids) |
| 3 Agent Programme/BO → **fiche chapitre** + **tableau de conformité** (lecture du texte officiel ; Ess. : version courte) | `agents/01-programme-bo.md`, `conformite-programme.md`, `programmes/00-principes.md`, fiche programme du chapitre |
| 4 Agent Évaluation (à rebours) → sujet, barème, correction | `agents/02-evaluation.md` |
| 5 Plan de séquence (toi) : une notion par séance, évaluation, bilan (+ tâche complexe si prévue) | rien de plus |
| 6 Production (outil Agent, en parallèle si possible). Ess. : Cours `04` + Exercices `05`, plus les ajouts demandés. Compl. : + Découverte `03`, Questions flash `06`, Tâche complexe `07` (si prévue), Figures `08` (si besoin). Donner à chacun sa fiche, la fiche chapitre, le plan, les extraits de sources | la fiche de l'agent lancé uniquement + `style-prof.md` + `charte-graphique.md` si Word |
| 7 Relecteur : exactitude, **conformité au programme (tableau vérifié contre le texte officiel)**, cohérence, durées ; corriger avant de continuer (Ess. : ciblé, voir budgets) | `agents/09-relecteur.md`, `conformite-programme.md` |
| 8 Exports : Word (cours, exercices, évaluation) ; Compl. ou ajouts : le reste | voir ci-dessous |
| 9 Livraison sur le Drive | `livraison-drive.md` (si pas déjà lu) |

Fichiers sous `references/agents/` (préfixe omis dans la table).

**Exports (étape 8)**
- Word élève (cours, activité, exercices) : Markdown aux styles de la charte, puis `python3 -I scripts/md_to_docx.py entree.md sortie.docx --niveau ... --chapitre ...` (équations natives Word).
- Contrôle programme : `python3 -I scripts/check_hors_programme.py <chapitre-id> sortie.docx`.
- JSON CreateDocMaths : `agents/10-createdocmaths.md` (schéma inclus) puis `python3 -I scripts/validate_seq_json.py fichier.json` ; corriger sur la seule sortie jusqu'à 0 erreur.
- Cahier modèle : `agents/11-cahier-modele.md`. Cahier de textes : `agents/12-cahier-de-textes.md`. Feuille de route : `agents/14-feuille-de-route.md`.

**Livraison sur le Drive du prof (étape 9)** : tout document créé est déposé sur le Drive, jamais seulement dans la conversation. Procédure, rangement et ids : `references/livraison-drive.md`.
