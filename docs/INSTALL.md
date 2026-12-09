# Installation

Environnement visé : session cloud Claude Code reliée à ce dépôt (aucune installation sur l'iPad).

## 1. Récupérer le dépôt
```bash
git clone https://github.com/Taki-glitch/maths-ai-team
cd maths-ai-team
git checkout setup/socle-initial   # tant que la branche n'est pas fusionnée dans main
```

## 2. Python et dépendances
Python ≥ 3.10.
```bash
python3 -m venv .venv && source .venv/bin/activate   # facultatif mais recommandé
pip install -e ".[dev]"
```
Installe SymPy, python-docx, PyYAML et pytest.

## 3. Pandoc (système)
Requis par `md_to_docx.py` et par `check_hors_programme.py` sur les `.docx`.
```bash
pandoc --version || sudo apt-get install -y pandoc
```

## 4. Vérifier
```bash
python -m maths_ai_team doctor    # diagnostic
python -m maths_ai_team verify-skill
pytest
```
`doctor` doit afficher uniquement des `[OK]`.

## 5. Base SQLite
Créée automatiquement au premier usage dans `data/maths_ai_team.sqlite` (ignorée par git).
Autre emplacement : variable `MATHS_AI_DB` ou option `--db`.

## 6. Google Drive (facultatif au départ)
Voir `docs/DRIVE_MCP.md`.
