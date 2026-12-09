# GitHub : tests automatiques et création de séquences

## 1. Tests à chaque push (`.github/workflows/tests.yml`)
À chaque push (toutes branches) et chaque pull request : installation (Python 3.12, pandoc), `doctor`, `verify-skill`, `build-agents --check`, `pytest`. Résultat dans l'onglet **Actions** du dépôt.

## 2. Deux façons simples de créer une séquence depuis l'iPad

### A. Session Claude Code sur le dépôt (la plus directe)
Ouvrir une session Claude Code sur `maths-ai-team`, puis taper `/mission`.
Sans argument, Claude pose des questions à choix (niveau, chapitre, séances, options). Avec arguments : `/mission 6ème | Les divisions | 5`.
Les livrables sont copiés dans `sequences/<id-mission>/`.

### B. Formulaire GitHub (app GitHub sur iPad)
**Issues → New issue → « Nouvelle séquence »** : menu du niveau, chapitre, nombre de séances, cases à cocher pour les productions facultatives. À l'ouverture de l'issue, le workflow `sequence-issue.yml` lance Claude Code, qui prépare la séquence, ouvre une pull request avec les livrables et commente l'issue.
Réservé au propriétaire du dépôt ; le texte de l'issue n'est jamais recopié dans le prompt (protection contre l'injection d'instructions). Le Drive n'est pas connecté dans ce mode.

## 3. À faire pour que tout fonctionne (dans l'ordre)
1. **Fusionner la branche `setup/socle-initial` dans `main`** (pull request). Les formulaires d'issues et les workflows déclenchés par une issue ne lisent que la branche par défaut.
2. Vérifier que l'onglet Actions montre la CI **verte**.
3. **Créer le label `sequence`** (Issues → Labels), s'il n'existe pas : le formulaire l'applique automatiquement.
4. Pour la voie B uniquement :
   - installer l'app GitHub de Claude sur le dépôt (`/install-github-app` dans Claude Code, ou la documentation de `anthropics/claude-code-action`) ;
   - ajouter dans *Settings → Secrets and variables → Actions* **un** des secrets : `ANTHROPIC_API_KEY` (facturation API) ou `CLAUDE_CODE_OAUTH_TOKEN` (abonnement Claude) ;
   - *Settings → Actions → General* : cocher « Allow GitHub Actions to create and approve pull requests ».
5. Faire un **premier essai sur un chapitre réel** et relire les productions.
6. Configurer Google Drive MCP (`docs/DRIVE_MCP.md`) pour la voie A.

## 4. Limites actuelles
- Les workflows n'ont pas pu être exécutés depuis cet environnement : voir `docs/STATUS.md` pour ce qui est réellement vérifié.
- La voie B consomme des crédits Claude à chaque issue et ne peut pas lire le Drive.
