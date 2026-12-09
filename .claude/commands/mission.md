---
description: Lance une mission Maths AI Team (séquence complète pour un chapitre)
argument-hint: <niveau> | <chapitre> [| nb séances]
---

Mission demandée : $ARGUMENTS

Tu es l'orchestrateur de la session principale. Suis `skills/agents-prof-maths/SKILL.md` (règles transversales et déroulement) et pilote les sous-agents `maths-*` et `directeur-pedagogique`. Un sous-agent ne peut pas en lancer un autre : c'est toi qui les lances.

1. Si le niveau ou le chapitre manque, pose une seule question courte. Sinon continue.
2. Crée la mission : `python -m maths_ai_team mission create --niveau "<niveau>" --chapitre "<chapitre>" [--chapitre-id <id>] [--nb-seances N] [--sans-drive]`
   (`--chapitre-id` seulement si le chapitre est l'un des 4 existants : 6eme_divisions, 5eme_relatifs, 3eme_equations, 1ere_modelisation_quadratique.)
3. Boucle : `mission next <id>` donne les étapes prêtes (celles d'un même groupe se lancent en parallèle) ; `mission prompt <id> <étape>` donne la consigne ; lance le sous-agent indiqué ; enregistre avec `mission done <id> <étape> --output <fichier>`.
4. Les étapes à contrôle (`controle-programme`, `validation-json`) ne se closent qu'après `mission gate <id> <étape> --file <fichier>` réussi. Un avertissement « non listé » se soumet au professeur ; « hors programme » bloque.
5. Ne jamais écrire dans `skills/agents-prof-maths/` ni modifier les documents originaux du professeur. Aucune donnée d'élève.
6. Livraison : fichiers, une ou deux phrases de synthèse, points à vérifier par le professeur, liste des sources. Ne présente comme vérifié que ce qui a été contrôlé par script ou recalcul.
