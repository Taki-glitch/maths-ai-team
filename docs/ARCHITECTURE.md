# Architecture

```
Professeur (iPad) → session Claude Code (cloud)
                      │  /mission, SKILL.md
                      ▼
   orchestrateur (maths_ai_team.orchestrator + SQLite)  ← carnet de bord, dépendances, contrôles
                      │ consignes par étape
                      ▼
   directeur-pedagogique   14 × maths-* (sous-agents)
                      │
                      ▼
   scripts ORIGINAUX du skill : md_to_docx, check_hors_programme, validate_seq_json
```

## Principes
- **Skill intact** : `skills/agents-prof-maths/` n'est jamais écrit ; `integrity/agents-prof-maths.sha256` + `verify-skill` + tests le garantissent.
- **Fiches reprises telles quelles** : les agents sont générés (`agents_build.py`) ; seul un en-tête YAML et un paragraphe sur la racine du skill sont ajoutés. Un test vérifie que chaque fiche est reprise sans modification.
- **Pas d'appel d'API ni de secret** : l'orchestrateur planifie, journalise et contrôle ; les agents sont exécutés par Claude Code.
- **Contrôles bloquants** : une étape à script ne peut être close sans résultat favorable enregistré en base.
- **Directeur pédagogique** : décide du cadrage, du plan et de l'arbitrage ; il rend un ordre de mission, car un sous-agent ne peut pas en lancer d'autres.

## Étapes du workflow (SKILL.md, « Déroulement »)
cadrage → (bibliothèque) → programme-bo → évaluation → plan-sequence → **production en parallèle** (découverte, cours, exercices, questions flash, [tâche complexe], [figures]) → relecture → word → contrôle-programme ; relecture → createdocmaths → validation-json ; [cahier modèle] [cahier de textes] [feuille de route] → livraison.

## Base SQLite (`db/schema.sql`)
`missions`, `steps`, `artifacts` (empreintes SHA-256), `validations`, `memoire`, `events`.
