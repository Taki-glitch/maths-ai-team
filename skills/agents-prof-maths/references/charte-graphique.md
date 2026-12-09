# Charte graphique des documents

Objectif : des documents harmonisés (cours, activités, exercices, évaluations, cahiers), lisibles, imprimables en noir et blanc, modifiables dans Word.

## Principes
- **Police** : Calibri (sans empattement), 11 pt ; titres en gras. Pas de police fantaisie.
- **Page** : A4, marges 2 cm, en-tête « Mathématiques — niveau — chapitre », pied de page « Page N ».
- **Couleurs** : marine `#1F3A5F` (titres), bleu `#2E75B6` (sous-titres, filets), ciel `#E8EEF7` (définitions). Les trois parcours gardent leurs couleurs : vert `#2E9E5B`, bleu `#2F6DB5`, rouge `#C0392B`.
- **Ne jamais coder une information par la couleur seule** : chaque encadré commence par un mot (Définition, Propriété, Méthode…).
- **Aéré** : un énoncé par bloc, espace pour répondre, consignes courtes (accessibilité : sujet aéré, police sans empattement).
- **Formules** : LaTeX `$...$` dans le Markdown → équations Word natives, modifiables.

## Styles disponibles (blocs `::: {custom-style="..."}`)

| Style | Usage |
|---|---|
| `Objectif` | objectif de l'activité ou de la séance (une phrase) |
| `Activite` | cadre de l'énoncé d'une activité de découverte |
| `Coup de pouce` | aide à la demande (activités, parcours Vert, tâches complexes) |
| `Question bilan` | question qui prépare l'institutionnalisation |
| `Encadre Definition` | définition (statut : définition) |
| `Encadre Propriete` | propriété, théorème (préciser « admise » ou « démontrée ») |
| `Encadre Methode` | méthode, procédure |
| `Encadre Exemple` | exemple résolu |
| `Encadre Remarque` | remarque, vocabulaire |
| `Encadre Attention` | erreur fréquente à éviter |
| `Encadre A retenir` | ce que l'élève doit savoir par cœur |
| `Parcours Vert` / `Parcours Bleu` / `Parcours Rouge` | bandeau de début de parcours d'exercices |
| `Correction` | corrigé rédigé (barre verte) |
| `Evaluation Titre` | titre d'exercice d'évaluation |
| `Bareme` | texte de barème |
| `Note fine` | mention discrète (sources, compétences) |
| styles de caractères `Mot cle`, `Mot a trou` | mot-clé en marine ; mot à compléter en rouge (cours à trous) |

Titre du document : champs `title` et `subtitle` du bloc YAML en tête du fichier. Titres de sections : `#`, `##`, `###`.

## Composition type d'un document

- **Activité de découverte** : `Objectif` → `Activite` (questions numérotées) → `Coup de pouce` → `Question bilan`.
- **Cours** : titre → (lycée : activité fil rouge) → sections `# I.`, `# II.` avec `Encadre Definition`, `Encadre Propriete`, `Encadre Methode`, `Encadre Exemple`, `Encadre A retenir` ; une phrase d'objectif en tête.
- **Exercices** : `Parcours Vert` → `Parcours Bleu` → `Parcours Rouge`, chaque parcours avec ses exercices numérotés ; corrigés dans un fichier séparé (`Correction`).
- **Évaluation** : option `--entete-eleve` (bandeau Nom, Prénom, Classe) ; titre, durée, calculatrice, note ; barème « Communiquer » (tableau) ; exercices avec `Evaluation Titre` et points entre crochets ; correction et barème dans un fichier séparé.
- **Tâche complexe** : `Objectif`, énoncé (`Activite`), cartes `Coup de pouce` numérotées, grille d'évaluation (tableau).
- **Cahier modèle** : cours + activités complétées, mêmes styles.

## Fabriquer un document

1. Écrire le contenu en Markdown (`contenu.md`) avec les styles ci-dessus.
2. Convertir :
   `python3 -I scripts/md_to_docx.py contenu.md "Niveau_Chapitre_Type_v1.docx" --niveau "1ère" --chapitre "Modélisation quadratique" [--entete-eleve]`
3. Vérifier :
   - structure et styles : convertir en PDF avec LibreOffice et regarder les pages (les équations peuvent ne pas s'afficher dans l'aperçu LibreOffice sans le module Math, elles sont bien dans le .docx et s'affichent dans Word) ;
   - formules : `pandoc fichier.docx -t markdown` doit restituer les `$...$` attendus.
4. Nom du fichier : `Niveau_Chapitre_Type_vN.docx` (lettres, chiffres, `_`, `-`, espaces).

## Régénérer le modèle
`python3 -I scripts/build_reference_docx.py assets/reference.docx` (modifier la palette en tête du script pour changer la charte ; elle s'applique ensuite à tous les nouveaux documents).

## Charte pour les diaporamas (questions flash)
Fond blanc, titre marine, une question par diapositive en grande taille (≥ 32 pt), réponse sur la diapositive suivante, numéro de question visible. Mêmes couleurs.
