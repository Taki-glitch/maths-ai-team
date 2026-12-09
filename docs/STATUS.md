# État réel des fonctionnalités (2026-12-09)

« Testé » = couvert par `pytest` (73 tests, tous verts) ou exécuté pendant la construction.

| Fonctionnalité | État | Preuve / limite |
|---|---|---|
| Skill original préservé | **Testé** | `verify-skill`, tests d'intégrité (32 fichiers) ; archive racine inchangée |
| 14 sous-agents + directeur : fichiers générés | **Testé** | fidélité des fiches, synchronisation, chemins référencés existants |
| Agents reconnus et exécutés par Claude Code | **Non testé** | aucune exécution réelle d'un sous-agent à ce stade |
| Commande `/mission` | **Non testée** | fichier écrit, jamais lancé dans Claude Code |
| Orchestrateur (étapes, dépendances, contrôles bloquants) | **Testé** | logique et base ; il ne lance pas les agents lui-même |
| SQLite (schéma, missions, mémoire) | **Testé** | base temporaire dans les tests |
| `validate_seq_json.py` via l'orchestrateur | **Testé** | sur 2 fixtures de test (valide / somme fausse) ; pas sur un vrai JSON du professeur |
| `check_hors_programme.py` | **Testé** | sur 2 fixtures et un `.docx` généré |
| `md_to_docx.py` | **Testé** | génération d'un `.docx` à partir d'une fixture ; mise en page non examinée visuellement |
| `build_reference_docx.py` | **Non exécuté** | présent, non utilisé |
| SymPy | **Testé** | `mathcheck` (égalité, résolution, somme du barème) |
| Configuration Drive (structure, secrets) | **Testé** | validation locale uniquement |
| Connexion Google Drive MCP | **Non testée / non configurée** | URL et authentification à fournir (`docs/DRIVE_MCP.md`) |
| Test sur un chapitre réel de bout en bout | **Non fait** | à faire avec un vrai chapitre |
| CI GitHub Actions (tests à chaque push) | **À confirmer par un run** | fichier validé et étapes rejouées localement ; résultat réel visible dans l'onglet Actions |
| Formulaire d'issue « Nouvelle séquence » | **Structure testée** | affichage dans GitHub non vérifié ; actif seulement après fusion dans main |
| Workflow `sequence-issue.yml` (Claude Code depuis une issue) | **Non testé** | exige l'app Claude, un secret, des droits Actions ; voir `docs/GITHUB.md` |
| `/mission` guidée (questions à choix) | **Non testée** | texte de la commande modifié, jamais exécuté dans Claude Code |
| Automatisations permanentes (cron, planification) | **Volontairement absentes** | demandé |

## Limites connues
- Les fixtures sont fictives (marquées « FIXTURE ») ; elles ne remplacent pas un JSON CreateDocMaths réel.
- Pour un chapitre sans fiche programme, le contrôle hors programme ne peut pas s'exécuter (message explicite) ; la fiche et son entrée dans `hors_programme.json` sont à créer avec le professeur.
