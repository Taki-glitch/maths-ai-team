# Maths AI Team : règles du dépôt

Projet d'un enseignant de mathématiques (6ème, 5ème, 3ème, 1ère tronc commun). Tout se pilote depuis un iPad, via l'environnement cloud.

## Règles impératives
- Ne jamais modifier ni supprimer `agents-prof-maths.skill` ni `skills/agents-prof-maths/` (skill original). `python -m maths_ai_team verify-skill` doit rester vert.
  Exception (2026-12-13) : le professeur a demandé d'y ajouter la vérification de conformité au programme ; l'ancienne archive est dans `integrity/archives/`. Toute autre modification de l'original reste interdite sans nouvelle demande explicite ; après une modification demandée, régénérer l'archive et le manifeste.
- Ne pas remplacer les programmes (scripts) du professeur par du contenu inventé : on les appelle, on ne les réécrit pas.
- Ne jamais déclarer une fonctionnalité opérationnelle sans test passé ; l'état réel est dans `docs/STATUS.md`.
- Aucun secret, jeton ni identifiant d'accès dans le dépôt. Aucune donnée d'élève (noms, notes).
- Pas d'automatisation permanente (cron, planification) à ce stade. La CI sur push et le formulaire d'issue, demandés par le professeur, sont autorisés.
- Un commit après chaque phase validée (tests verts).

## Pour travailler
- Le skill est lisible par Claude Code via `.claude/skills/agents-prof-maths`.
- Sous-agents : `.claude/agents/` (générés par `python -m maths_ai_team build-agents` depuis les fiches).
- Mission : commande `/mission`, ou `python -m maths_ai_team mission ...`.
- Tests : `pytest`.
