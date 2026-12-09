# Utilisation

## Lancer une mission (dans Claude Code)
```
/mission 6ème | Les divisions | 5 séances
```
La session principale suit `SKILL.md` et pilote les sous-agents. Un sous-agent ne peut pas en lancer un autre : l'enchaînement est assuré par la session principale, avec l'orchestrateur comme carnet de bord.

## Commandes de l'orchestrateur
```bash
python -m maths_ai_team mission create --niveau "6ème" --chapitre "Les divisions" \
    --chapitre-id 6eme_divisions --nb-seances 5 [--sans-drive] [--options figures,tache-complexe,...]
python -m maths_ai_team mission status  <id>
python -m maths_ai_team mission next    <id>          # étapes prêtes (même groupe = en parallèle)
python -m maths_ai_team mission prompt  <id> <étape>  # consigne à exécuter
python -m maths_ai_team mission start   <id> <étape>
python -m maths_ai_team mission done    <id> <étape> --output fichier [--note ...]
python -m maths_ai_team mission gate    <id> <étape> --file fichier [--accepter-non-liste]
python -m maths_ai_team mission list
```
Options facultatives : `drive` (par défaut), `tache-complexe`, `figures`, `cahier-modele`, `cahier-de-textes`, `feuille-de-route`.
Les productions vont dans `workspace/<id-mission>/` (ignoré par git).

### Contrôles bloquants
- `validation-json` : `validate_seq_json.py` doit renvoyer 0 erreur.
- `controle-programme` : `check_hors_programme.py` ; « hors programme » bloque ; « non listé » exige `--accepter-non-liste` (décision du professeur). Il faut un `--chapitre-id` parmi les 4 chapitres existants.

## Outils directs (scripts originaux)
```bash
python -m maths_ai_team to-docx cours.md cours.docx --niveau "6ème" --chapitre "Divisions" [--entete-eleve]
python -m maths_ai_team check-programme 6eme_divisions cours.docx
python -m maths_ai_team validate-json sequence_xxx.json
python -m maths_ai_team sympy egal "(x+1)**2" "x**2+2*x+1"
python -m maths_ai_team sympy resoudre "3*x+5 = 20"
```

## Mémoire
```bash
python -m maths_ai_team memoire set tutoiement "oui" --niveau "6ème" --source professeur
python -m maths_ai_team memoire get tutoiement --niveau "6ème"
```
Uniquement des choix du professeur et des règles de style : **jamais de données d'élèves**.

## Régénérer les agents
Si une fiche du skill change : `python -m maths_ai_team build-agents` (vérification : `--check`).
