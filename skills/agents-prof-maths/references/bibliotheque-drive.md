# Bibliothèque Drive : exploiter et apprendre des documents du professeur

Objectif : plus le professeur dépose de documents dans son Drive, plus les agents produisent des contenus fidèles à sa pratique, en réutilisant ses exercices et ses morceaux de cours.

## 1. Où ranger (arborescence `Maths/`)
- `00_Ressources_officielles` : BO, programmes, attendus, documents de formation (sources de référence).
- `01_6eme`, `02_5eme`, `03_3eme`, `04_1ere_TC` : un dossier par chapitre (`Chapitre_...`) avec `01_Fiche_chapitre`, `02_Sequence_JSON`, `03_Seances`, `04_Cours`, `05_Activites_decouverte`, `06_Exercices`, `07_Evaluation`, `08_Taches_complexes`, `09_Cahier_modele`, `10_Cahier_de_textes`.
- `90_Modeles` : modèles de documents du professeur (cours, évaluation, fiche séance).
- `99_Archives`, `_A_SUPPRIMER` : jamais lus pour produire.
- `00_INDEX` (créé par Claude dans `Maths`) : index des documents du professeur (voir §4).

Tout document du professeur déposé dans le dossier d'un chapitre (ou `90_Modeles`) est une **source de première priorité**. Un exercice ou un morceau de cours isolé peut être déposé tel quel, de préférence avec un nom explicite (ex. `Ex_equations_parcours_bleu_mise_en_equation.docx`).

## 2. Priorité des sources
1. Documents du professeur (exercices, cours, évaluations, fiches).
2. Programmes, attendus, documents de formation du dossier `00_Ressources_officielles`.
3. Contenu généré (toujours signalé comme tel).
Le programme prime sur tout pour le **périmètre** (ce qui est autorisé) ; les documents du professeur priment pour le **style, les formulations et les choix pédagogiques**.

## 3. Protocole de lecture (connecteur Drive)
1. `search_files` dans le dossier du chapitre, puis dans `90_Modeles`, puis les autres chapitres du même niveau.
2. `read_file_content` (Google Docs) ou `download_file_content` (Word, PDF) ; extraire le texte avec pandoc ou pdftotext si besoin.
3. Classer chaque document trouvé : type (exercice, cours, activité, évaluation, tâche complexe), niveau, chapitre, notion, parcours (Vert/Bleu/Rouge), compétences, statut (finalisé, brouillon).
4. Réutiliser : citer l'exercice repris (« exercice du professeur : nom du fichier »), l'adapter sans trahir son énoncé, harmoniser la mise en forme avec la charte.
5. Compléter plutôt que dupliquer : proposer ce qui manque (parcours absent, correction manquante, questions flash, évaluation).

## 4. Limites du connecteur Drive (à respecter)
- Le connecteur ne peut **modifier, déplacer ou supprimer que les fichiers qu'il a créés**. Les originaux du professeur sont en lecture seule : ne jamais tenter de les changer ; travailler sur des **copies** et créer de nouveaux fichiers.
- Vérifier `canEdit` / `canMoveItemWithinDrive` / `canTrash` avant tout changement ; si faux, ignorer et lister les fichiers au professeur à la fin.
- Index : créer `Maths/00_INDEX/Index_bibliotheque` (Google Sheets ou Docs créé par le connecteur) listant : nom, lien, niveau, chapitre, type, parcours, notion, compétences, statut, date. Le mettre à jour (le connecteur peut modifier ce qu'il a créé).
- Tout document produit est enregistré dans le dossier du chapitre concerné, avec un nom du type `6e_Divisions_Cours_v1.docx`.

## 5. Apprentissage du style (feedback loop)
- À chaque lecture de documents du professeur, mettre à jour `references/style-prof.md` côté session (puis proposer au professeur de conserver les nouveautés dans `90_Modeles/Style_prof` créé par Claude) : tournures de consignes, structure des exercices, barèmes, longueur du cours, vocabulaire, présentation.
- Quand le professeur dépose une **version modifiée** d'un document produit par les agents, comparer (original généré vs version corrigée) et en tirer des règles : ce qu'il supprime, ajoute, reformule. Les consigner dans `Style_prof` sous « Corrections récurrentes ».
- Ne jamais généraliser à partir d'un seul document : une règle de style n'est retenue qu'après deux occurrences ou une confirmation du professeur.
- Demander confirmation avant d'appliquer une règle de style qui change le contenu mathématique.

## 6. Réutilisation des exercices
- Chercher d'abord dans la bibliothèque un exercice qui couvre la capacité visée ; sinon créer.
- Proposer au professeur le tableau « capacité du programme → exercices existants → manques ».
- Respecter les parcours : un exercice marqué Vert/Bleu/Rouge garde son parcours.
- Aucune donnée élève ; supprimer noms et notes éventuels d'un document repris.

## 7. Contrôles de conformité (obligatoires avant livraison)
1. Fiche programme du chapitre lue (`references/programmes/`).
2. `python3 -I scripts/check_hors_programme.py <chapitre-id> <fichier>` : corriger toute notion « explicite » ; justifier ou retirer les « non listées ».
3. Chaque exercice et chaque question du cours est reliée à une capacité du programme (tableau de couverture dans la fiche chapitre).
4. Les attendus de fin d'année (fichiers « attendus ») sont couverts par l'évaluation.

## 8. Index unique à trier (créé le 2026-12-09)
Tableur `Index_bibliotheque_a_trier` (dossier `Maths/00_INDEX` id 1046SzdgMlioglwEGd7YAGJMAofcIvBx1), id 1WZisN8HMv__dnqhNNTeVCERhPD4za-GtttVccply-H4 : 1 304 lignes (889 documents du professeur, 415 d'un collègue, A. Mercière, surtout 3ème).
Colonnes : Utile ? (Oui / Non / À vérifier), Chapitre, Remarques, Auteur (Moi / Collègue), Nom, Type, Niveau, Format, Modifié, Lien, Id.

### Règle d'usage obligatoire
- **Seules les lignes marquées « Oui » servent de base** pour créer séances, cours, exercices, évaluations. « Non », « À vérifier » ou vide : ne pas s'appuyer dessus.
- Un document « Oui » reste vérifié mathématiquement avant reprise ; toute erreur trouvée est signalée au professeur.
- Auteur = Collègue : s'en inspirer, citer le nom, ne pas le présenter comme un document du professeur.
- Le professeur peut trier, filtrer, ajouter des lignes ; la colonne Id sert à retrouver le fichier.
- Type et niveau sont déduits des noms de fichiers : la colonne Chapitre, renseignée par le professeur, fait foi.
- Exclus : images, vidéos, raccourcis, lecteurs partagés de l'établissement, documents d'élèves. Aucun document personnel antérieur à juillet 2026 n'a été trouvé.

## 10. Manuels scolaires
Dossier Drive `Manuels scolaires` (id 1E2DdjZ17sJ1JhMw2uLeG_1hU2ky1hX3m) : captures de pages par niveau / manuel / chapitre. Lecture seule. Utilisés par l'agent Feuille de route (`references/agents/14-feuille-de-route.md`). Ne jamais recopier les énoncés dans les documents produits : citer page et numéro.
