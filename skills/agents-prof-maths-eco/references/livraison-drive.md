# Drive du prof : ids et livraison

## Ids
`Maths` 1f1icxdQmsTeAKJsa7Kn9W1_CsPaaiC97 · Ressources officielles 1nswwsXrbri-Y99p_L24Q06kAR12cU0X4 · 6ème 1UJQyFv0JQ2T84X3G2B6EdTALyAskGZ5i · 5ème 1Nr-4Z0hfT6S3uZMsYBMFgstW0MdUFcnu · 3ème 11REQMRaXjzrzFequOC0EZP6a1uKuEMi5 · 1ère TC 1d_EG1gtquOGlv16B4GLKHJyRAH4FxLwb · Modèles 110lmhG-0KdXtgHhvcnEfbU9uNHUOtb7n · `00_INDEX` 1046SzdgMlioglwEGd7YAGJMAofcIvBx1 · index `Index_bibliotheque_a_trier` 1WZisN8HMv__dnqhNNTeVCERhPD4za-GtttVccply-H4. Le connecteur ne modifie que les fichiers qu'il a créés.


## Livraison (étape 9)
1. Dossier : sous le dossier du niveau (ids ci-dessus), chercher `Chapitre_<Nom>` (`search_files`, `parentId = '<id>'`) ; absent → `create_file` de type dossier `application/vnd.google-apps.folder`, puis ses sous-dossiers `01_Fiche_chapitre`, `02_Sequence_JSON`, `03_Seances`, `04_Cours`, `05_Activites_decouverte`, `06_Exercices`, `07_Evaluation`, `08_Taches_complexes`, `09_Cahier_modele`, `10_Cahier_de_textes` (ne créer que ceux utiles).
2. Rangement : fiche chapitre → 01 ; JSON → 02 ; cours → 04 ; découverte → 05 ; exercices et corrigés → 06 ; évaluation sujet et correction → 07 ; tâche complexe → 08 ; cahier modèle → 09 ; cahier de textes → 10 ; questions flash et feuille de route → racine du chapitre.
3. Dépôt d'un .docx **sans conversion** (styles et équations Word conservés) : `sha256sum fichier.docx`, puis `create_file` avec `title` (`6eme_Divisions_Cours_v1.docx`), `parentId`, `contentMimeType` `application/vnd.openxmlformats-officedocument.wordprocessingml.document`, `base64Content` = `sha256:<hex>:<chemin absolu>`, `disableConversionToGoogleType` = true. JSON : `contentMimeType` `application/json`, même principe.
4. Nouveaux fichiers seulement, jamais d'écrasement (nouvelle version = `_v2`). Vérifier que la taille déposée = taille locale.
5. Conversion en Google Doc seulement si le prof la demande.
6. Réponse finale : liens Drive des fichiers (`viewUrl`), 1-2 phrases (production, points à vérifier par le prof), sources.
