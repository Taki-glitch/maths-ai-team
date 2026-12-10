---
title: "Chapitre : Les divisions"
subtitle: "6ème — Trace écrite (cours pour le cahier), séances 1 à 5"
---

<!-- Mission 20261209-220841-6eme-les-divisions, étape « cours » (agent Cours, fiche 04-cours.md).
     Forme retenue : cours complet rédigé pour le cahier (collège), avec quelques mots à trous
     (style « Mot a trou », au plus deux par encadré) : la notion est une reprise du CM, l'élève
     doit écrire lui-même la méthode et les exemples pour la mémoriser.
     Structure en 2 parties, cohérente avec le cours déjà distribué par le professeur
     (« Cours Divisions » : partie 1 division euclidienne ; « Cours division décimale » : partie 2),
     vérification systématique par la multiplication. Les paragraphes I à V suivent les séances 1 à 5
     de 05-plan-sequence.md.
     Tous les exemples chiffrés sont recalculés par 07-cours-verif.py (sortie 07-cours-verif.out.txt :
     « TOUT EST VERIFIE »). Aucun nombre de l'évaluation n'est réutilisé.
     Référence : Programme de mathématiques pour le cycle 3, PDF p. 13-14, BOENJS du 17 avril 2025
     (numéro non confirmé, non écrit). Vocabulaire dividende / diviseur / quotient / reste :
     document « Exemples de réussite » 6e, 2025 (02-extraits-bo.md, B3). -->

::: {custom-style="Objectif"}
Objectif du chapitre : savoir effectuer une division euclidienne ou une division décimale, choisir la bonne division pour résoudre un problème et contrôler son résultat.
:::

::: {custom-style="Note fine"}
Forme : cours complet rédigé, à recopier dans le cahier ; les mots en rouge sont à compléter par l'élève. Programme de mathématiques pour le cycle 3 (BOENJS du 17 avril 2025), classe de 6ème, « Les nombres entiers et décimaux ».
:::

# Partie 1 : la division euclidienne

# I. Sens de la division euclidienne et vocabulaire (séance 1)

Dans l'activité « Roses », on avait 95 roses.

- Pour faire des bouquets de 7 roses, on a cherché **combien de fois 7 roses sont contenues dans 95 roses** : on a fait des groupes de 7.
- Pour répartir les roses dans 7 vases, on a cherché **combien de roses il y a dans chaque vase** : on a fait 7 parts égales.

Dans les deux cas, c'est le même calcul : $95 = 7 \times 13 + 4$.

::: {custom-style="Encadre Definition"}
**Définition (les deux sens de la division).**

- Chercher **le nombre de parts égales** (combien de fois un nombre est contenu dans un autre ?) : c'est une division **quotition** (groupement).
- Chercher **la valeur d'une part** quand on partage en un nombre donné de parts égales : c'est une division **partition** (partage).
:::

::: {custom-style="Encadre Definition"}
**Définition (division euclidienne et vocabulaire).**

Effectuer la **division euclidienne** d'un nombre entier par un nombre entier non nul, c'est chercher **combien de fois** le second est contenu dans le premier, et **ce qu'il reste**.

- Le nombre que l'on divise s'appelle le [dividende]{custom-style="Mot a trou"}.
- Le nombre par lequel on divise s'appelle le [diviseur]{custom-style="Mot a trou"}.
- Le résultat entier s'appelle le **quotient**.
- Ce qui reste s'appelle le **reste**.
:::

::: {custom-style="Encadre Propriete"}
**Propriété (admise).** Dans une division euclidienne, on a toujours l'égalité :

**dividende = diviseur × quotient + reste**, avec **reste < diviseur**.
:::

::: {custom-style="Encadre Exemple"}
**Exemple.** La division euclidienne de 157 par 6 donne :

$157 = 6 \times 26 + 1$ et $1 < 6$.

157 est le dividende, 6 est le diviseur, 26 est le quotient, 1 est le reste.

Avec les unités (activité « Roses ») : 95 roses $=$ 13 $\times$ 7 roses $+$ 4 roses. On peut faire 13 bouquets de 7 roses et il reste 4 roses. Dans 7 vases, on met 13 roses par vase et il reste 4 roses.
:::

::: {custom-style="Encadre Methode"}
**Méthode (vérifier une division euclidienne).**

1. Je calcule diviseur × quotient + reste : je dois retrouver le dividende.
2. Je vérifie que le reste est **strictement inférieur** au diviseur.

Si l'une des deux conditions n'est pas remplie, le résultat est faux.
:::

::: {custom-style="Encadre Exemple"}
**Exemple.** Vérifier que 157 divisé par 6 donne un quotient de 26 et un reste de 1.

$6 \times 26 + 1 = 156 + 1 = 157$ : on retrouve le dividende. De plus, $1 < 6$. Le résultat est juste.
:::

::: {custom-style="Encadre Attention"}
**Attention (erreur fréquente).** L'égalité $157 = 6 \times 25 + 7$ est vraie, mais ce **n'est pas** la division euclidienne de 157 par 6, car le reste 7 n'est pas inférieur au diviseur 6 : on pouvait encore faire un groupe de 6. Le quotient est 26 et le reste est 1.
:::

::: {custom-style="Encadre Remarque"}
**Remarque.** Quand le reste est 0, la division « tombe juste ». Par exemple $63 = 7 \times 9 + 0$, donc $63 = 7 \times 9$ : 63 est un **multiple** de 7, 7 est un **diviseur** de 63, 63 est **divisible** par 7 (vocabulaire déjà vu à l'école primaire).
:::

::: {custom-style="Encadre A retenir"}
**À retenir.** dividende = diviseur × quotient + reste, avec reste < diviseur. Savoir nommer les quatre nombres d'une division.
:::

# II. Poser une division euclidienne (séance 2)

Dans l'activité, on a posé $3\,128 \div 24$ en construisant la table des multiples de 24 et en se demandant à chaque étape « combien de fois 24 dans … ? ». On a trouvé $3\,128 = 24 \times 130 + 8$ : le dernier chiffre du quotient est un **zéro**, il ne faut pas l'oublier.

::: {custom-style="Encadre Methode"}
**Méthode (poser une division euclidienne, diviseur entier inférieur à 100).**

1. **J'écris la table des multiples** du diviseur (de 1 à 9 fois).
2. **Je prends le premier dividende partiel** : le plus petit nombre formé par les premiers chiffres du dividende qui est supérieur ou égal au diviseur. Son dernier chiffre donne le rang du premier chiffre du quotient : je connais ainsi **le nombre de chiffres du quotient**.
3. **Je cherche combien de fois le diviseur est contenu** dans le dividende partiel (table des multiples), j'écris ce chiffre au quotient, je soustrais le produit : le reste partiel doit être inférieur au diviseur.
4. **J'abaisse le chiffre suivant** du dividende et je recommence. Si le diviseur n'est pas contenu dans le nouveau nombre, j'écris [0]{custom-style="Mot a trou"} au quotient avant d'abaisser le chiffre suivant.
5. **Je vérifie** : diviseur × quotient + reste = dividende, et reste < diviseur.
:::

::: {custom-style="Encadre Exemple"}
**Exemple.** Effectuer la division euclidienne de 6 345 par 21.

Table de 21 : 21 ; 42 ; 63 ; 84 ; 105 ; 126 ; 147 ; 168 ; 189.

Premier dividende partiel : 63 (6 est plus petit que 21, mais 63 ne l'est pas). Le 3 de 63 est le chiffre des centaines : le quotient a **3 chiffres** (centaines, dizaines, unités).

| Étape | Dividende partiel | Combien de fois 21 ? | Produit | Reste partiel |
|---|---|---|---|---|
| Centaines | 63 | 3 | 63 | 0 |
| Dizaines (on abaisse 4) | 4 | 0 | 0 | 4 |
| Unités (on abaisse 5) | 45 | 2 | 42 | 3 |

Le quotient est 302 et le reste est 3 : $6\,345 = 21 \times 302 + 3$.

Vérification : $21 \times 302 + 3 = 6\,342 + 3 = 6\,345$ et $3 < 21$.
:::

::: {custom-style="Encadre Attention"}
**Attention (erreur fréquente : le zéro oublié).** Trouver « quotient 32, reste 3 » est faux : $21 \times 32 + 3 = 675$, et non 6 345. On l'aurait vu avant de calculer : le quotient a 3 chiffres, et $6\,300 \div 21 = 300$, donc le quotient est proche de 300.
:::

::: {custom-style="Encadre A retenir"}
**À retenir.** Avant de poser : écrire la table des multiples du diviseur et prévoir le nombre de chiffres du quotient. Chaque fois que l'on abaisse un chiffre, on écrit un chiffre au quotient (éventuellement 0).
:::

# Partie 2 : la division décimale

# III. Diviser un nombre décimal par un nombre entier inférieur à 10 (séance 3)

Dans l'activité « Partager 7 € entre 4 personnes », la division euclidienne $7 = 4 \times 1 + 3$ ne suffisait pas : il restait 3 €. On a transformé ce reste en dixièmes (30 dixièmes), puis en centièmes, et on a trouvé que chaque personne reçoit **1,75 €**. Puis on a calculé $43{,}2 \div 8 = 5{,}4$.

::: {custom-style="Encadre Definition"}
**Définition (division décimale).** Effectuer la **division décimale** d'un nombre (le dividende) par un nombre entier non nul (le diviseur), c'est chercher le nombre, appelé **quotient**, tel que :

**diviseur × quotient = dividende**.

On note ce quotient « dividende ÷ diviseur ». Par exemple $7 \div 4 = 1{,}75$ car $4 \times 1{,}75 = 7$.
:::

::: {custom-style="Encadre Methode"}
**Méthode (poser une division décimale, diviseur entier non nul inférieur à 10).**

1. Je divise la **partie entière** du dividende comme dans une division euclidienne.
2. Au moment où j'abaisse le **chiffre des dixièmes**, j'écris la [virgule]{custom-style="Mot a trou"} au quotient.
3. Je continue. S'il reste quelque chose et qu'il n'y a plus de chiffre à abaisser, j'ajoute des **zéros** au dividende (9 855 = 9 855,0 = 9 855,00) et je continue jusqu'à obtenir un reste [nul]{custom-style="Mot a trou"} (ou jusqu'à la précision demandée).
4. Je vérifie par la multiplication : diviseur × quotient = dividende.
:::

::: {custom-style="Encadre Exemple"}
**Exemple 1 (dividende entier).** Calculer $9\,855 \div 6$.

| Étape | Dividende partiel | Combien de fois 6 ? | Produit | Reste partiel |
|---|---|---|---|---|
| Milliers | 9 | 1 | 6 | 3 |
| Centaines (on abaisse 8) | 38 | 6 | 36 | 2 |
| Dizaines (on abaisse 5) | 25 | 4 | 24 | 1 |
| Unités (on abaisse 5) | 15 | 2 | 12 | 3 |
| Dixièmes (on ajoute un 0 et on écrit la virgule au quotient) | 30 | 5 | 30 | 0 |

$9\,855 \div 6 = 1\,642{,}5$. Vérification : $6 \times 1\,642{,}5 = 9\,855$.
:::

::: {custom-style="Encadre Exemple"}
**Exemple 2 (dividende décimal).** Calculer $986{,}3 \div 5$.

| Étape | Dividende partiel | Combien de fois 5 ? | Produit | Reste partiel |
|---|---|---|---|---|
| Centaines | 9 | 1 | 5 | 4 |
| Dizaines (on abaisse 8) | 48 | 9 | 45 | 3 |
| Unités (on abaisse 6) | 36 | 7 | 35 | 1 |
| Dixièmes (on abaisse 3 et on écrit la virgule au quotient) | 13 | 2 | 10 | 3 |
| Centièmes (on ajoute un 0) | 30 | 6 | 30 | 0 |

$986{,}3 \div 5 = 197{,}26$. Vérification : $5 \times 197{,}26 = 986{,}3$.
:::

::: {custom-style="Encadre Propriete"}
**Propriété (admise).** Pour tout nombre décimal $a$ et tout nombre entier $b$ non nul : $(a \div b) \times b = a$.

On s'en sert pour **vérifier** une division décimale. Par exemple $(7 \div 4) \times 4 = 1{,}75 \times 4 = 7$.
:::

::: {custom-style="Encadre Attention"}
**Attention (erreur fréquente : la virgule mal placée).** Écrire $986{,}3 \div 5 = 19{,}726$ est faux : $5 \times 19{,}726 = 98{,}63$, et non 986,3. Un ordre de grandeur le montre aussi : 986,3 est proche de 1 000, et $1\,000 \div 5 = 200$, donc le quotient est proche de 200.
:::

::: {custom-style="Encadre Remarque"}
**Remarque.** Certaines divisions ne s'arrêtent jamais. Pour $10 \div 3$, on obtient toujours le reste 1 et le chiffre 3 au quotient : 3,333… On peut seulement en donner une **valeur approchée**, par exemple 3,33 (et $3 \times 3{,}33 = 9{,}99$, pas tout à fait 10).
:::

::: {custom-style="Encadre A retenir"}
**À retenir.** On écrit la virgule au quotient quand on abaisse le chiffre des dixièmes. On peut ajouter des zéros après la virgule du dividende. On vérifie avec : diviseur × quotient = dividende.
:::

# IV. Résoudre un problème de division (séance 4)

Dans l'activité « Le jus d'orange », deux questions se ressemblaient mais demandaient deux divisions différentes :

- verser 1,5 L, soit 150 cL, dans 8 verres de façon équitable : **partition**, réponse exacte, division décimale : $150 \div 8 = 18{,}75$, chaque verre contient 18,75 cL ;
- remplir des verres de 20 cL avec 1,25 L, soit 125 cL : **quotition**, réponse entière, division euclidienne : $125 = 20 \times 6 + 5$, on remplit 6 verres et il reste 5 cL.

::: {custom-style="Encadre Methode"}
**Méthode (résoudre un problème de division).**

1. **Je reconnais la division** : que partage-t-on, et en combien de parts égales ? (partition) ou combien de fois … est-il contenu dans … ? (quotition). Je peux faire un schéma en barre.
2. **Je choisis la division** : si la réponse doit être un nombre entier (objets, personnes, bus…), division **euclidienne** ; si la part peut être décimale (prix, longueur, volume…), division **décimale**.
3. **J'interprète le reste** : faut-il garder le quotient, ou ajouter 1 pour que tout soit pris en compte ?
4. **Je rédige une phrase-réponse** avec l'unité.
:::

::: {custom-style="Encadre Exemple"}
**Exemple 1 (division euclidienne, reste à interpréter).** Il faut transporter 536 passagers avec des bus de 45 places. Combien de bus faut-il ?

On cherche combien de fois 45 places sont contenues dans 536 passagers (quotition), réponse entière : $536 = 45 \times 11 + 41$.

11 bus transportent 495 passagers ; il reste 41 passagers, il faut donc un bus de plus.

**Il faut 12 bus.**
:::

::: {custom-style="Encadre Exemple"}
**Exemple 2 (division décimale).** Un coupon de tissu coûte 3 € le mètre. On a payé 15,60 €. Quelle est la longueur du coupon ?

On cherche combien de fois 3 € sont contenus dans 15,60 €, et la longueur peut être décimale : $15{,}60 \div 3 = 5{,}2$. Vérification : $3 \times 5{,}2 = 15{,}6$.

**Le coupon mesure 5,2 m.**
:::

::: {custom-style="Encadre Exemple"}
**Exemple 3 (durées).** Convertir 195 min en heures et minutes. Dans 1 h, il y a 60 min : $195 = 60 \times 3 + 15$.

**195 min = 3 h 15 min.**
:::

::: {custom-style="Encadre Attention"}
**Attention (erreurs fréquentes).**

- Ne pas confondre quotient et reste dans la réponse : dans l'exemple des bus, 41 n'est pas le nombre de bus.
- Ne pas diviser dans le mauvais sens : on divise la quantité totale (536 passagers) par la taille d'un groupe (45 places), et non l'inverse.
:::

::: {custom-style="Encadre A retenir"}
**À retenir.** Partition : chercher la valeur d'une part. Quotition : chercher le nombre de parts. Réponse entière : division euclidienne, et on réfléchit au reste. Toujours une phrase-réponse avec l'unité.
:::

# V. Contrôler un quotient par un ordre de grandeur (séance 5)

Dans l'activité « Le détective des divisions », on a trouvé les erreurs sans poser les divisions : par exemple $4\,872 \div 8 = 69$ est impossible, car $4\,800 \div 8 = 600$ ; le bon quotient est 609 (un zéro avait été oublié).

::: {custom-style="Encadre Methode"}
**Méthode (contrôler un quotient).**

1. **Ordre de grandeur** : je remplace le dividende par un nombre proche, facile à diviser par le diviseur, et je calcule mentalement.
2. **Nombre de chiffres** : je prévois le nombre de chiffres de la partie entière du quotient (premier dividende partiel).
3. **Vérification** : je contrôle par la multiplication (diviseur × quotient + reste = dividende, ou diviseur × quotient = dividende).
:::

::: {custom-style="Encadre Exemple"}
**Exemple 1.** Un élève a écrit $75{,}5 \div 5 = 1{,}51$.

Ordre de grandeur : $75{,}5$ est proche de 75 et $75 \div 5 = 15$. Le quotient doit être proche de 15 : 1,51 est faux (virgule mal placée). En posant : $75{,}5 \div 5 = 15{,}1$. Vérification : $5 \times 15{,}1 = 75{,}5$.
:::

::: {custom-style="Encadre Exemple"}
**Exemple 2.** Un élève a écrit « 5 628 divisé par 28 donne 21 ».

Ordre de grandeur : $5\,600 \div 28 = 200$. Le quotient doit être proche de 200, il a 3 chiffres : 21 est faux. Le bon quotient est 201 (reste 0), car $28 \times 201 = 5\,628$.
:::

::: {custom-style="Encadre A retenir"}
**À retenir.** Avant ou après chaque division, je contrôle avec un ordre de grandeur. Un zéro oublié ou une virgule mal placée donnent un résultat beaucoup trop petit ou beaucoup trop grand.
:::

# Je sais… (bilan du chapitre)

Je coche quand je sais faire.

| Je sais… | Oui | Pas encore |
|---|---|---|
| nommer le dividende, le diviseur, le quotient et le reste d'une division | ☐ | ☐ |
| poser une division euclidienne par un nombre entier inférieur à 100 sans oublier de zéro au quotient | ☐ | ☐ |
| vérifier une division euclidienne : diviseur × quotient + reste = dividende, et reste < diviseur | ☐ | ☐ |
| diviser un nombre décimal ou entier par un nombre entier non nul inférieur à 10 en plaçant bien la virgule | ☐ | ☐ |
| reconnaître une division dans un problème (partage ou groupement) et choisir division euclidienne ou décimale | ☐ | ☐ |
| interpréter le reste et écrire une phrase-réponse avec l'unité | ☐ | ☐ |
| contrôler un quotient avec un ordre de grandeur | ☐ | ☐ |
| diviser mentalement un nombre décimal par 10, 100 ou 1 000 | ☐ | ☐ |
