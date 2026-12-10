# Livraison : 6ème, « Les divisions » (5 séances de 55 min + évaluation en S6)

Mission 20261209-220841-6eme-les-divisions, terminée le 2026-12-10.

## Fichiers
- `docx/6eme_Divisions_Cours.docx` : trace écrite S1 à S5 (élève)
- `docx/6eme_Divisions_Activites_Decouverte.docx` : 5 activités, avec la partie professeur
- `docx/6eme_Divisions_Exercices.docx` et `docx/6eme_Divisions_Exercices_Corriges.docx` : Vert / Bleu / Rouge par séance
- `docx/6eme_Divisions_Questions_Flash.docx` : 5 séries de 6 questions (CM2 et automatismes)
- `docx/6eme_Divisions_Evaluation_Sujet.docx` et `docx/6eme_Divisions_Evaluation_Correction.docx` : 50 min, 20 points
- `6eme_Divisions_CreateDocMaths.json` : fiche séquence et 6 séances
- `travail/` : cadrage, extraits du programme, fiche chapitre, plan, relecture, scripts de vérification et leurs sorties

## Vérifié par script
- Tous les calculs : scripts `travail/*-verif.py`, tous « TOUT EST VERIFIE » après les corrections de la relecture.
- Barème : total de 20 ; somme des phases : 55 min par séance.
- `check_hors_programme.py 6eme_divisions` : aucune alerte sur les 7 Word.
- `validate_seq_json.py` : 0 erreur, 6 avertissements (dates vides).

## Non vérifié
- Rendu visuel dans Word : un aperçu LibreOffice a été regardé pour le cours et l'évaluation. Les équations natives Word sont dans le fichier, mais LibreOffice ne les affiche pas.
- Import réel dans CreateDocMaths.
- Les citations ont été contrôlées seulement contre `travail/02-extraits-bo.md`, recopié du PDF du programme.

## À valider par le professeur
Voir `travail/10-relecture.md` § « À soumettre » :
- Le chapitre est déjà commencé en classe (séances des 30/11, 03/12 et 07/12) : quelles séances garder ?
- Évaluation en S6, durée de 55 min.
- Numéro du BO (seule la date du 17 avril 2025 est attestée).
- Jus d'orange en S4, déjà proche d'une activité faite avec le manuel.
- Encadré « diviser par 10, 100, 1 000 » à ajouter au cours.
- Charge de la fiche Bleu en S5 ; plan B en cas de retard (non écrit).
- Dates et classe dans le JSON.
