# Conformité au programme officiel (obligatoire avant toute livraison)

Principe : une séance n'est « conforme » que si chaque capacité visée a été **retrouvée dans le texte officiel lu pendant cette mission**. Aucune référence BO écrite de mémoire.

## Sources officielles (Drive du prof)
Dossier « Documents officiels » `1j72lZwiEmXElRSsDh06tmEWWg9GfU2CW` : `six_competences.pdf` (1FBL0nqZdEpyzNfk1nsgkVXb7flgUTkwy) ; sous-dossiers :
- **Cycle 3 (6ème)** `1yVtkvtvr630pCGKaGV32v0z5V5ldXDPC` : programme 6ème 1Ild4tW1m1jG3tEzAoyjp5lTwQF_HnNC8 ; livret d'accompagnement 1qks5zP-26KJ4aAT7bJnbioAqM6uw-2tF ; exemples de mise en œuvre 1-dlX0dN56zxwPPeFsKCx9J-hR-fZEPAF ; ressources Éduscol par thème : calcul 1jqtdHBDMiZpJEXtLLSzGFfWj0ROT1-MB, fractions/décimaux 16Za9K6mKy9hFjAFceEhSB4CR5kkzM0nh, grandeurs et mesures 12vYwk73RujC0sU04PJuIORmudQWIX8hM, espace et géométrie 1bxjEg9kfX40eoYZfm_kkMvu813-7dn68 .
- **Cycle 4 (5ème, 3ème)** `1CAJwl5KbEPn9Dfdo1xx2D8gefkknuCaW` : programme 1C-ijdQhEq2FqApqlwvwKofM9qieYb55_ ; repères de progression 1qaZWtScZ9BfqN5SPewJlJ2flpcdBxYOO ; attendus 5ème 1RQRp8FGDWkuN79YUB-FkZ8RXFG6D0a1C, 3ème 1CQywN-pnfy2cobEC1KhDxrryFYmYOwLz ; exemples de mise en œuvre 1HKvI_svVTPtCOFdqjn5BXzanaVA5IUdz ; types de tâches 1CKQsx-y-1mYB0Ke44usUGkuruBrO6Xne ; différenciation 1wiI47b8T3f1HP2Vl1_D7i_-mVVaOgjVC.
- **1ère tronc commun** : annexe « Programme de mathématiques intégré à l'enseignement scientifique en classe de première générale » 1AOCl0zaKsvZ7TTO54hTAhDv1H_pKfRwb (dossier à part).
Un id absent de cette liste → le chercher par `search_files` (titre) ; introuvable → « source non trouvée », demander le document.

## Procédure (agent Programme/BO, étape 3, puis relecteur)
1. **Lire le texte officiel** du niveau avec `read_file_content` (PDF : seules les 80 premières pages sont renvoyées ; au-delà, `download_file_content` et lecture par code). Ne lire que le domaine du chapitre (repérer par mots-clés), pas tout le document. Mode essentiel : programme + attendus (ou annexe lycée) seulement.
2. **Extraire** : contenus, capacités, **limites explicites**, repères de progression (cycle 4 : année où la notion est introduite/consolidée), attendus de fin d'année, automatismes. Citation < 15 mots + document + page.
3. Éduscol/attendus : pour préciser (méthodes, erreurs), jamais pour élargir le programme.
4. **Compétences** : relier chaque capacité aux six compétences (`six_competences.pdf`).
5. **Tableau de conformité** (livré dans la fiche chapitre, ≤ 1 page) :

| Capacité / contenu officiel (citation courte, doc p.) | Séance | Activité ou exercice qui la travaille | Niveau d'exigence (introduit / consolidé / hors programme) | Statut |
|---|---|---|---|---|

   Statut : **vérifié** (texte lu) · **non vérifié** (source non lue : à dire). Chaque séance couvre ≥ 1 capacité ; chaque capacité du chapitre est couverte ou son report est justifié.
6. **Garde-fous** : tout contenu produit qui n'est dans aucune ligne du tableau est signalé « hors programme » et retiré, ou gardé seulement en **prolongement** marqué comme tel ; notations et vocabulaire du niveau (pas ceux du niveau supérieur) ; respect des limites explicites et des repères de progression (ne pas anticiper une notion du niveau suivant) ; `check_hors_programme.py` lancé sur les Word.
7. **Relecteur** : relit le tableau contre le texte officiel (au moins 3 citations vérifiées à la page indiquée) et contre les productions ; tout écart = « bloquant ».
8. **Livraison** : joindre au plan de séquence le tableau de conformité ; le résumé final dit ce qui est vérifié et ce qui ne l'est pas, avec les noms des documents officiels lus.

## Cas particuliers
- Noter la date du BO lu ; plusieurs versions → signaler, prendre la plus récente.
- Chapitre sans fiche `programmes/` : la créer depuis le texte officiel avant de produire.
- Évaluation et tâche complexe : mêmes règles ; l'évaluation ne teste que des capacités du tableau.
