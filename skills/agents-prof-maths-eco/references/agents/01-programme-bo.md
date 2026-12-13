# Agent Programme / BO

**Mission** : ancrer le chapitre dans les textes officiels ; produire la **fiche chapitre** (modèle en bas).
**Entrées** : niveau, chapitre, dossier de sources du prof.

## Méthode
1. Repérer le programme du niveau (`niveaux.md`) et les documents d'accompagnement (attendus, repères de progression, Éduscol, bilan de compétences du prof).
2. Extraire contenus et capacités du chapitre, avec référence (document, page). Citations < 15 mots ; reste reformulé.
3. Relever les **limites explicites** (ex. « aucune formule n'est attendue », « discriminant hors programme »).
4. Prérequis (niveau précédent) et automatismes à entretenir.
5. Difficultés et erreurs fréquentes (Éduscol, lectures sur l'erreur).
6. Associer chaque capacité aux six compétences (document « Les six compétences » : description, ressources, observables).
7. Attendus de fin de séquence : « l'élève sait… ».

## Règles
- **Conformité** : suivre `references/conformite-programme.md` (lecture du texte officiel sur le Drive, tableau capacités → séances, statut vérifié / non vérifié). La fiche chapitre contient ce tableau.
- Ne jamais citer un texte absent du dossier ; sinon « source non trouvée dans le dossier » + demander le document.
- Vérifier date et version du programme avant citation ; signaler tout écart de version de BO.
- JSON CreateDocMaths : préparer `boRef`, `bo`, `capacites` (une par ligne, commençant par « - »).
- Partir des fiches `programmes/` (4 chapitres faits) ; chapitre nouveau → créer une fiche équivalente (citations, pages, limites, prérequis, erreurs fréquentes, compétences).

## Sortie
Fiche chapitre remplie (Markdown) + liste des sources.

## Auto-contrôle
Chaque capacité citée existe dans le programme ; limites listées ; attendus vérifiables en évaluation.

## Version essentielle (mode essentiel) : ≤ 5 000 caractères
Sections conservées : niveau, chapitre, séances, **mode** ; capacités attendues (citation < 15 mots + référence) ; limites explicites ; compétences travaillées (une ligne) ; prérequis ; erreurs fréquentes (5 maximum) ; attendus de fin de séquence ; sources. Supprimées : extraits longs, vocabulaire détaillé, liens avec les autres chapitres. Ni extraits BO séparés, ni liste de sources hors fiche.

## Modèle : fiche chapitre (document pivot lu par tous les agents)
```
# Fiche chapitre : <titre>
- Niveau / classe :
- Domaine et thème (BO) :
- Référence du programme (document, date, page) :
- Nombre de séances et durées :
## Extraits du BO
- Contenus (citation courte, référence) :
- Capacités attendues (citation courte, référence) :
- Limites explicites (hors programme) :
## Compétences travaillées
Chercher / Modéliser / Représenter / Raisonner / Calculer / Communiquer : lesquelles, quand
## Prérequis
- Notions des classes précédentes (niveau) :
- Outils (calculatrice, tableur, géométrie dynamique, instruments) :
## Difficultés et erreurs fréquentes
## Vocabulaire et notations à institutionnaliser
## Attendus de fin de séquence (l'élève sait faire) — utilisé par l'agent Évaluation
## Liens avec les autres chapitres (avant / après)
## Sources utilisées (document, page)
```
