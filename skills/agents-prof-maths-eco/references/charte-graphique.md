# Charte graphique

Documents harmonisés, lisibles, imprimables en noir et blanc, modifiables dans Word.

## Principes
- **Police** Calibri 11 pt (sans empattement), titres en gras ; pas de fantaisie.
- **Page** A4, marges 2 cm, en-tête « Mathématiques — niveau — chapitre », pied « Page N ».
- **Couleurs** : marine `#1F3A5F` (titres), bleu `#2E75B6` (sous-titres, filets), ciel `#E8EEF7` (définitions). Parcours : vert `#2E9E5B`, bleu `#2F6DB5`, rouge `#C0392B`.
- **Jamais d'information par la couleur seule** : chaque encadré commence par un mot (Définition, Propriété, Méthode…).
- **Aéré** : un énoncé par bloc, espace pour répondre, consignes courtes.
- **Formules** : LaTeX `$...$` dans le Markdown → équations Word natives.
- **Rendu v2** : titre en texte marine avec filet (pas d'aplat), interlignage 1,08, parcours Vert/Bleu/Rouge en teinte claire + barre colorée (lisibles en noir et blanc), tableaux avec marges internes, pied « Page N / M ».
- **Encadrés** : un encadré = une idée, écrite en phrases ; pas de liste à puces dedans (elle sortirait du cadre).
- **`--entete-eleve`** (bandeau Nom/Prénom/Classe) : évaluations et documents à rendre seulement, pas pour cours ni corrigés.

## Styles : blocs `::: {custom-style="..."}`
| Style | Usage |
|---|---|
| `Objectif` | objectif activité/séance (une phrase) |
| `Activite` | cadre de l'énoncé de découverte |
| `Coup de pouce` | aide à la demande (activités, Vert, tâches complexes) |
| `Question bilan` | prépare l'institutionnalisation |
| `Encadre Definition` | définition |
| `Encadre Propriete` | propriété, théorème (préciser « admise » ou « démontrée ») |
| `Encadre Methode` | méthode, procédure |
| `Encadre Exemple` | exemple résolu |
| `Encadre Remarque` | remarque, vocabulaire |
| `Encadre Attention` | erreur fréquente |
| `Encadre A retenir` | à savoir par cœur |
| `Parcours Vert` / `Parcours Bleu` / `Parcours Rouge` | bandeau de début de parcours |
| `Correction` | corrigé rédigé (barre verte) |
| `Evaluation Titre` | titre d'exercice d'évaluation |
| `Bareme` | barème |
| `Note fine` | mention discrète (sources, compétences) |
| caractères `Mot cle`, `Mot a trou` | mot-clé marine ; mot à compléter rouge (cours à trous) |

Titre : champs `title` et `subtitle` du bloc YAML en tête. Sections : `#`, `##`, `###`.

## Compositions types
- **Découverte** : `Objectif` → `Activite` (questions numérotées) → `Coup de pouce` → `Question bilan`.
- **Cours** : titre → (lycée : activité fil rouge) → `# I.`, `# II.` avec `Encadre Definition/Propriete/Methode/Exemple/A retenir` ; phrase d'objectif en tête.
- **Exercices** : `Parcours Vert` → `Bleu` → `Rouge`, exercices numérotés ; corrigés dans un fichier séparé (`Correction`).
- **Évaluation** : `--entete-eleve` (bandeau Nom, Prénom, Classe ; ne pas répéter de ligne « Nom : … » dans le Markdown) ; titre, durée, calculatrice, note ; barème « Communiquer » (tableau) ; `Evaluation Titre` + points entre crochets ; correction et barème en fichier séparé.
- **Tâche complexe** : `Objectif`, énoncé (`Activite`), cartes `Coup de pouce` numérotées, grille d'évaluation (tableau).
- **Cahier modèle** : cours + activités complétées, mêmes styles.

## Fabriquer un document
1. Markdown (`contenu.md`) avec ces styles.
2. `python3 -I scripts/md_to_docx.py contenu.md "Niveau_Chapitre_Type_v1.docx" --niveau "1ère" --chapitre "Modélisation quadratique" [--entete-eleve]`
3. Vérifier : structure/styles (PDF via LibreOffice ; équations parfois absentes de l'aperçu LibreOffice sans module Math, présentes dans le .docx) ; formules : `pandoc fichier.docx -t markdown` restitue les `$...$`.
4. Nom : `Niveau_Chapitre_Type_vN.docx` (lettres, chiffres, `_`, `-`, espaces).

## Diaporamas (questions flash)
Fond blanc, titre marine, une question par diapositive (≥ 32 pt), réponse sur la suivante, numéro visible, mêmes couleurs.
