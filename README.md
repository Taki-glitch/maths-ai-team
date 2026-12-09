# maths-ai-team

Équipe d'agents Claude Code qui aide un professeur de mathématiques (6ème, 5ème, 3ème, 1ère tronc commun) à préparer des séquences complètes : fiche chapitre ancrée dans le BO, évaluation, séances, cours, exercices, Word, JSON CreateDocMaths.

Tout repose sur le skill original **`agents-prof-maths.skill`**, conservé intact (racine du dépôt, et extrait dans `skills/agents-prof-maths/`). Ce dépôt ajoute autour : 14 sous-agents + un directeur pédagogique, un orchestrateur de missions, une base SQLite, la préparation Google Drive MCP et des tests.

## Contenu

| Chemin | Rôle |
|---|---|
| `agents-prof-maths.skill` | Archive originale (non modifiée) |
| `skills/agents-prof-maths/` | Skill extrait à l'identique (32 fichiers, SHA-256 dans `integrity/`) |
| `.claude/agents/` | 14 agents `maths-*` (fiches reprises telles quelles) + `directeur-pedagogique` |
| `.claude/commands/mission.md` | Commande `/mission` |
| `.claude/skills/agents-prof-maths` | Lien vers le skill, pour Claude Code |
| `src/maths_ai_team/` | Orchestrateur, SQLite, validateurs, SymPy, contrôle Drive |
| `db/schema.sql` | Schéma SQLite |
| `config/`, `.mcp.json.example` | Préparation Drive MCP (sans secret) |
| `tests/` | Tests automatisés (`pytest`) |
| `.github/` | CI (tests à chaque push), formulaire « Nouvelle séquence », workflow Claude Code |
| `sequences/` | Livrables des missions |
| `docs/` | `INSTALL`, `USAGE`, `GITHUB`, `ARCHITECTURE`, `DRIVE_MCP`, `AUDIT`, `STATUS` |

## Démarrage rapide

```bash
pip install -e ".[dev]"      # puis pandoc si absent (voir docs/INSTALL.md)
python -m maths_ai_team doctor
pytest
```

Puis, dans Claude Code : `/mission` (questions guidées) ou `/mission 6ème | Les divisions | 5`. Mise en route GitHub : [`docs/GITHUB.md`](docs/GITHUB.md).

## État réel

Voir [`docs/STATUS.md`](docs/STATUS.md) : ce qui est testé, ce qui ne l'est pas encore.
