---
description: Lance une mission Maths AI Team (séquence complète pour un chapitre)
argument-hint: "[niveau | chapitre | nb séances]  (vide = questions guidées)"
---

Mission demandée : $ARGUMENTS

Tu es l'orchestrateur de la session principale. Suis `skills/agents-prof-maths/SKILL.md` (règles transversales et déroulement) et pilote les sous-agents `maths-*` et `directeur-pedagogique`. Un sous-agent ne peut pas en lancer un autre : c'est toi qui les lances.

0. **Saisie guidée.** Si le niveau ou le chapitre manque (arguments vides, ou demande issue d'un formulaire GitHub incomplète), pose-les avec l'outil de questions à choix (AskUserQuestion) quand il est disponible : niveau (6ème, 5ème, 3ème, 1ère tronc commun), chapitre (proposer les 4 chapitres existants : divisions en 6ème, relatifs en 5ème, équations en 3ème, modélisation quadratique en 1ère, ou un autre à saisir), nombre de séances, productions facultatives (tâche complexe, figures, cahier modèle, cahier de textes, feuille de route), Drive disponible oui/non. Une seule série de questions, puis tu démarres. Sans outil de questions, pose une seule question courte en texte.
1. Crée la mission : `python -m maths_ai_team mission create --niveau "<niveau>" --chapitre "<chapitre>" [--chapitre-id <id>] [--nb-seances N] [--options a,b] [--sans-drive]`
   (`--chapitre-id` seulement si le chapitre est l'un des 4 existants : 6eme_divisions, 5eme_relatifs, 3eme_equations, 1ere_modelisation_quadratique.)
2. Boucle : `mission next <id>` donne les étapes prêtes (celles d'un même groupe se lancent en parallèle) ; `mission prompt <id> <étape>` donne la consigne ; lance le sous-agent indiqué ; enregistre avec `mission done <id> <étape> --output <fichier>`.
3. Les étapes à contrôle (`controle-programme`, `validation-json`) ne se closent qu'après `mission gate <id> <étape> --file <fichier>` réussi. Un avertissement « non listé » se soumet au professeur ; « hors programme » bloque.
4. Ne jamais écrire dans `skills/agents-prof-maths/` ni modifier les documents originaux du professeur. Aucune donnée d'élève.
5. Livraison : copie les livrables dans `sequences/<id-mission>/`, puis donne les fichiers, une ou deux phrases de synthèse, les points à vérifier par le professeur et la liste des sources. Ne présente comme vérifié que ce qui a été contrôlé par script ou recalcul.
