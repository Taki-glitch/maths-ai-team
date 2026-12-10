# Charte graphique

Documents harmonisés, lisibles, imprimables en noir et blanc, modifiables dans Word.

## Principes
- **Police** Calibri 11 pt (sans empattement), titres en gras ; pas de fantaisie.
- **Page** A4, marges 2 cm, **sans en-tête ni pied de page**.
- **Couleurs** : marine `#1F3A5F` (titres), bleu `#2E75B6` (sous-titres, filets), ciel `#E8EEF7` (définitions). Parcours : vert `#2E9E5B`, bleu `#2F6DB5`, rouge `#C0392B`.
- **Jamais d'information par la couleur seule** : chaque encadré commence par un mot (Définition, Propriété, Méthode…).
- **Aéré** : un énoncé par bloc, espace pour répondre, consignes courtes.
- **Formules** : LaTeX `$...$` dans le Markdown → équations Word natives.
- **Rendu v2** : titre en texte marine avec filet (pas d'aplat), interlignage 1,08, parcours Vert/Bleu/Rouge en teinte claire + barre colorée (lisibles en noir et blanc), tableaux avec marges internes.
- **Encadrés** : un encadré = une idée, écrite en phrases ; pas de liste à puces dedans (elle sortirait du cadre).
- **`--entete-eleve`** : une ligne « Nom : …… Prénom : …… » (pas de classe), **évaluations uniquement** ; jamais sur cours, exercices, découverte, corrigés.
- **Fiche élève épurée** (cours, découverte, exercices, tâche, cartes) : titre, `Objectif` (gardé, utile à l'élève), consignes, questions, espace de réponse. **Jamais** : durée, compétences, sources/pages du manuel, organisation, matériel détaillé, erreurs attendues, corrigés, mise en commun. Ces éléments vont dans la **fiche professeur** (fichier séparé, ou plan de séance) ; `Note fine` est réservé à la fiche professeur.
- **Inspiration du manuel** (mise en page seulement, jamais de texte ni d'énoncé recopié) : rubriques nettes et courtes (Méthode, Énoncé, Solution commentée avec étapes numérotées 1, 2, 3…, Remarque), titres de rubrique en bandeau coloré, numéros d'exercices bien visibles, activités de type jeu/cartes à découper.

## Styles : blocs `::: {custom-style="..."}`
| Style | Usage |
|---|---|
| `Objectif` | objectif activité/séance (une phrase) |
| `Activite` | cadre de l'énoncé de découverte |
| `Coup de pouce` | petit indice en une phrase dans une feuille (sinon : cartes ci-dessous) |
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

## Cartes coup de pouce (à découper)
Bloc `:::cartes` (une carte par ligne `couleur | titre | texte`, couleurs `jaune orange rouge vert bleu violet`), rendu en cartes colorées numérotées (« Carte 1 · titre »), 2 par ligne, à découper :
```
:::cartes
jaune | Je comprends | Reformule l'énoncé avec tes mots.
orange | Je choisis | Quelle propriété du cours peux-tu utiliser ?
vert | Je calcule | Pose chaque étape.
:::
```
Progression par couleur : jaune = comprendre, orange = choisir l'outil, vert = première étape, bleu = vérifier, rouge = rédiger, violet = aller plus loin. Pas de « | » dans le texte. Le sens est porté par le numéro et le titre, pas par la couleur seule. Les cartes forment une feuille à part (« cartes à découper », imprimée en couleur ou non) distribuée à la demande.

Titre : champs `title` et `subtitle` du bloc YAML en tête. Sections : `#`, `##`, `###`.

## Compositions types
- **Découverte** : `Objectif` → `Activite` (questions numérotées) → `Question bilan`, indices en cartes `:::cartes` si besoin.
- **Cours** : titre → (lycée : activité fil rouge) → `# I.`, `# II.` avec `Encadre Definition/Propriete/Methode/Exemple/A retenir` ; phrase d'objectif en tête.
- **Exercices** : `Parcours Vert` → `Bleu` → `Rouge`, exercices numérotés ; corrigés dans un fichier séparé (`Correction`).
- **Évaluation** : `--entete-eleve` (ligne Nom, Prénom ; ne pas répéter de ligne « Nom : … » dans le Markdown) ; titre, calculatrice, note ; barème « Communiquer » (tableau) ; `Evaluation Titre` + points entre crochets ; correction et barème en fichier séparé.
- **Tâche complexe** : `Objectif`, énoncé (`Activite`), cartes `:::cartes` (feuille à part), grille d'évaluation (tableau).
- **Cahier modèle** : cours + activités complétées, mêmes styles.

## Fabriquer un document
1. Markdown (`contenu.md`) avec ces styles.
2. `python3 -I scripts/md_to_docx.py contenu.md "Niveau_Chapitre_Type_v1.docx" --niveau "1ère" --chapitre "Modélisation quadratique" [--entete-eleve]`
3. Vérifier : structure/styles (PDF via LibreOffice ; équations parfois absentes de l'aperçu LibreOffice sans module Math, présentes dans le .docx) ; formules : `pandoc fichier.docx -t markdown` restitue les `$...$`.
4. Nom : `Niveau_Chapitre_Type_vN.docx` (lettres, chiffres, `_`, `-`, espaces).

## Diaporamas (questions flash)
Fond blanc, titre marine, une question par diapositive (≥ 32 pt), réponse sur la suivante, numéro visible, mêmes couleurs.
