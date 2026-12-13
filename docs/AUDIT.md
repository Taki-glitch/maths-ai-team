# Audit de l'archive `agents-prof-maths.skill`

Audit réalisé le 2026-12-09, avant toute modification du dépôt.

## Constat

- Archive ZIP valide (`zipfile.testzip()` sans erreur), méthode « store » (non compressée).
- 32 fichiers à l'origine (33 depuis l'ajout de conformite-programme.md le 2026-12-13), 115489 octets de contenu ; un seul dossier racine `agents-prof-maths/`.
- Aucun chemin absolu ni `..` dans l'archive (extraction sûre).
- L'archive téléversée est **identique** (SHA-256 `2962a9f4…1b7a`) à celle déjà présente à la racine du dépôt.
- Contenu : 1 `SKILL.md`, 14 fiches agents, 4 scripts Python, 1 gabarit Word, 6 fiches programme + 1 JSON de termes hors programme, et 7 documents de référence.

## Dépendances détectées dans les scripts originaux

| Script | Dépendances |
|---|---|
| `validate_seq_json.py` | bibliothèque standard uniquement |
| `check_hors_programme.py` | standard ; **pandoc** (système) pour lire les `.docx` |
| `md_to_docx.py` | **python-docx**, **pandoc** |
| `build_reference_docx.py` | **python-docx** |

SymPy n'est appelé par aucun script : le skill l'exige (règle transversale 5) pour que les agents recalculent les résultats.

## Points d'attention

- Les fiches agents renvoient à `references/...` et `scripts/...` (relatifs à la racine du skill).
- Les agents 13 et 14 dépendent d'un connecteur Google Drive (lecture seule sur les originaux du professeur).
- `SKILL.md` contient des identifiants de dossiers Drive (non secrets). Aucun mot de passe, jeton ou clé n'est présent.
- Un sous-agent Claude Code ne peut pas en lancer un autre : l'orchestration se fait depuis la session principale (voir `docs/ARCHITECTURE.md`).

## Inventaire (chemin dans le skill, taille en octets)

| Fichier | Octets |
|---|---|
| `SKILL.md` | 7781 |
| `assets/reference.docx` | 12328 |
| `references/agents/01-programme-bo.md` | 2113 |
| `references/agents/02-evaluation.md` | 3051 |
| `references/agents/03-decouverte.md` | 2757 |
| `references/agents/04-cours.md` | 2646 |
| `references/agents/05-exercices.md` | 2751 |
| `references/agents/06-questions-flash.md` | 2065 |
| `references/agents/07-tache-complexe.md` | 2693 |
| `references/agents/08-figures.md` | 2109 |
| `references/agents/09-relecteur.md` | 2248 |
| `references/agents/10-createdocmaths.md` | 2667 |
| `references/agents/11-cahier-modele.md` | 1893 |
| `references/agents/12-cahier-de-textes.md` | 2023 |
| `references/agents/13-bibliotheque.md` | 1271 |
| `references/agents/14-feuille-de-route.md` | 4858 |
| `references/bibliotheque-drive.md` | 6709 |
| `references/charte-graphique.md` | 4461 |
| `references/fiche-chapitre.md` | 1041 |
| `references/json-createdocmaths.md` | 3253 |
| `references/niveaux.md` | 4151 |
| `references/programmes/00-principes.md` | 2593 |
| `references/programmes/1ere_modelisation_quadratique.md` | 3060 |
| `references/programmes/3eme_equations.md` | 2425 |
| `references/programmes/5eme_relatifs.md` | 2667 |
| `references/programmes/6eme_divisions.md` | 2727 |
| `references/programmes/hors_programme.json` | 2974 |
| `references/style-prof.md` | 1373 |
| `scripts/build_reference_docx.py` | 9792 |
| `scripts/check_hors_programme.py` | 2285 |
| `scripts/md_to_docx.py` | 4161 |
| `scripts/validate_seq_json.py` | 6563 |

Les empreintes SHA-256 de chaque fichier sont dans `integrity/agents-prof-maths.sha256`.
