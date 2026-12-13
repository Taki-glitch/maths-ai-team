# État réel des fonctionnalités (2026-12-09)

« Testé » = couvert par `pytest` (73 tests, tous verts) ou exécuté pendant la construction.

| Fonctionnalité | État | Preuve / limite |
|---|---|---|
| Skill original préservé | **Testé** | `verify-skill`, tests d'intégrité (33 fichiers) ; **modifié le 2026-12-13 à la demande du prof** : ajout de l'étape de conformité (`conformite-programme.md` + 3 lignes dans SKILL.md, agents 01 et 09) ; ancienne archive conservée dans `integrity/archives/` |
| 14 sous-agents + directeur : fichiers générés | **Testé** | fidélité des fiches, synchronisation, chemins référencés existants |
| Agents reconnus et exécutés par Claude Code | **Testé** | mission 20261209-220841-6eme-les-divisions : directeur, bibliothèque, programme-bo, évaluation, découverte, cours, exercices, questions flash, relecteur, createdocmaths exécutés ; tâche complexe, figures, cahier modèle, cahier de textes, feuille de route non exécutés |
| Commande `/mission` | **Testée** | lancée avec arguments (6ème, Les divisions, 5) le 2026-12-09 ; mode guidé sans argument non testé |
| Orchestrateur (étapes, dépendances, contrôles bloquants) | **Testé** | logique et base ; il ne lance pas les agents lui-même |
| SQLite (schéma, missions, mémoire) | **Testé** | base temporaire dans les tests |
| `validate_seq_json.py` via l'orchestrateur | **Testé** | 2 fixtures + JSON réel de la mission 6ème divisions (0 erreur) ; import dans CreateDocMaths non testé |
| `check_hors_programme.py` | **Testé** | sur 2 fixtures et un `.docx` généré |
| `md_to_docx.py` | **Testé** | génération d'un `.docx` à partir d'une fixture ; mise en page non examinée visuellement |
| `build_reference_docx.py` | **Non exécuté** | présent, non utilisé |
| SymPy | **Testé** | `mathcheck` (égalité, résolution, somme du barème) |
| Configuration Drive (structure, secrets) | **Testé** | validation locale uniquement |
| Connexion Google Drive MCP | **Non testée / non configurée** | URL et authentification à fournir (`docs/DRIVE_MCP.md`) |
| Test sur un chapitre réel de bout en bout | **Fait (6ème divisions)** | `sequences/20261209-220841-6eme-les-divisions/` ; import CreateDocMaths et rendu Word non vérifiés par le professeur |
| CI GitHub Actions (tests à chaque push) | **Testé** | run GitHub Actions réussi sur `setup/socle-initial` (33 s, 73 tests) le 2026-12-09 |
| Formulaire d'issue « Nouvelle séquence » | **Structure testée** | affichage dans GitHub non vérifié ; actif seulement après fusion dans main |
| Workflow `sequence-issue.yml` (Claude Code depuis une issue) | **Non testé** | exige l'app Claude, un secret, des droits Actions ; voir `docs/GITHUB.md` |
| `/mission` guidée (questions à choix) | **Non testée** | texte de la commande modifié, jamais exécuté dans Claude Code |
| Skill allégé `agents-prof-maths-eco` (structure, règles métier, scripts identiques) | **Testé** | `tests/test_eco_skill.py` ; original vérifié intact par `verify-skill` ; gain mesuré −26 à −37 % de tokens lus (estimation) |
| Skill éco sur une séquence réelle (qualité des documents) | **Non testé** | à comparer avec la mission `20261209-220841-6eme-les-divisions` ; voir `docs/OPTIMISATION.md` |
| Charte v2 (`reference.docx` du skill éco) | **Structure testée, rendu vu en aperçu** | mêmes styles que l'original (test) ; rendu examiné via LibreOffice sur la séquence 6ème divisions ; **équations non visibles dans l'aperçu LibreOffice, non vérifiées dans Word** |
| Dépôt direct sur le Drive par le skill éco | **Non testé avec la version éco** | procédure décrite d'après les fichiers déjà déposés par la mission du 2026-12-09 (docx intacts, sous-dossiers 01-10) |
| Modes essentiel / complet du skill éco | **Structure testée** | `tests/test_eco_skill.py` (modes, budgets chargés à la demande, ids Drive issus de l'original, poids lu −53 % en essentiel) ; **non essayé sur un vrai chapitre**, gain réel en tokens non mesuré |
| Étape « conformité au programme » (`conformite-programme.md`, tableau capacités → séances, lecture du texte officiel sur le Drive) | **Consignes écrites, présence testée** | **jamais exécutée sur un vrai chapitre** ; lecture réelle des PDF (80 pages max par appel) non éprouvée ; coût : ≈ +1 000 tokens par séquence complète |
| Charte v3 : cartes coup de pouce colorées, sans en-tête/pied, Nom/Prénom en évaluation (`md_to_docx.py` éco, écart assumé avec l'original) | **Testée (structure) et rendu vu en aperçu LibreOffice** | `test_md_to_docx_cartes_et_entete` ; **couleurs non vérifiées à l'impression ni dans Word/iPad ; équations non vérifiées dans Word** |
| Fiches élèves épurées, questions flash vidéoprojecteur + cahier (consignes des agents 02/03/05/06/07) | **Consignes écrites et testées (présence)** | **jamais essayées sur un vrai chapitre** ; mise en page inspirée du manuel non faite à l'identique : seules la structure et le texte des captures étaient lisibles |
| Automatisations permanentes (cron, planification) | **Volontairement absentes** | demandé |

## Limites connues
- Les fixtures sont fictives (marquées « FIXTURE ») ; elles ne remplacent pas un JSON CreateDocMaths réel.
- Pour un chapitre sans fiche programme, le contrôle hors programme ne peut pas s'exécuter (message explicite) ; la fiche et son entrée dans `hors_programme.json` sont à créer avec le professeur.
