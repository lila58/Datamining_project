# Projet Datamining – Citycycle

**Auteur :** Jalila Ouedraogo  
**Questions traitées :** Q3 et Q4  
**Notebook :** `notebooks/Q3_Q4.ipynb`

## Nettoyage des données

Le fichier des trajets contenait 760 lignes. Après suppression de 60 doublons exacts, il reste 700 trajets.

Les valeurs manquantes (températures et types d'abonnement) n'ont pas été traitées, car je n'utilise pas ces colonnes.

J'ai gardé les 6 trajets avec une distance négative ou une durée de 1 440 minutes : l'erreur porte sur une colonne que je n'utilise pas, et le départ a bien eu lieu. Aucun de ces trajets n'est à 8 h.

Toutes les stations des trajets existent dans le fichier des stations. La capacité a été convertie en nombre entier.

Le fichier n'a pas de dates, et un même lundi à 8 h va de 8,9 °C à 27,3 °C : il mélange donc plusieurs semaines. J'ai fait l'hypothèse d'une **semaine représentative** (tous les lundis regroupés, etc.).

## Q3 – Combien de trajets partiront de chaque station demain à 8 h ?

### Méthode

J'ai construit un tableau avec une ligne par station et par jour (140 × 7 = 980 lignes), et le nombre de départs à 8 h dans chaque case, y compris les zéros.

J'ai choisi les variables avec une matrice de corrélation : le type de quartier, la capacité et le week-end. J'ai écarté la position, l'altitude et les interventions (aucun lien avec les départs), la température et la pluie (connues seulement quand un trajet existe), et l'abonnement, la durée, la distance et l'arrivée (connues seulement après le départ : ce serait de la fuite de données).

J'ai comparé la régression linéaire et le kNN en régression à une référence simple : prévoir toujours la moyenne. La cible est un nombre, d'où la régression ; la régression linéaire a des coefficients lisibles ; le kNN ne suppose pas de relation linéaire et utilise un StandardScaler, car il calcule des distances.

J'ai vérifié les résultats par validation croisée à 5 paquets, avec le RMSE. Avec 94 % de cases à zéro, le MAE donnerait la meilleure note à la prévision « toujours zéro », inutile pour les camionnettes.

Comme la prévision station par station ne marchait pas, j'ai regroupé les stations en 3 zones avec un K-Means sur leur position (nord, sud-ouest, sud-est ; k = 3 choisi par le coude de l'inertie). J'ai ensuite additionné les prévisions par zone et par jour, avec cette fois le jour exact (lundi, mardi…) comme variable.

### Résultats

- 920 cases sur 980 sont à zéro (94 %) : il n'y a que 61 départs à 8 h.
- **Station par station, aucun modèle ne bat la moyenne** : 0,2445 pour la moyenne, 0,2458 pour la régression, 0,2468 avec le jour exact. Le kNN ne fait pas mieux.
- La raison : une station active en début de semaine ne l'est pas plus en fin de semaine (corrélation de −0,10). Là où il y a eu un départ, la régression prévoit en moyenne 0,062 ; là où il n'y en a pas eu, 0,063.
- **Par zone et par jour, la régression devient utile** : RMSE de 1,27 (R² 0,49), contre 1,33 pour le kNN et 1,62 pour la moyenne. Ce résultat vaut sous l'hypothèse de la semaine représentative.
- Prévision pour demain à 8 h : sur tout le réseau, de 4 départs le samedi à 13 le vendredi, soit environ 1 à 5 départs par zone selon le jour. Le modèle ne dit pas dans quelle station.

### Recommandation

Je propose une camionnette par zone, à valider selon la capacité des camionnettes, les distances et les stocks de vélos.

La règle d'au moins 1 à 2 vélos par station avant 8 h est un seuil, pas une livraison partout : la camionnette prend les vélos des stations qui débordent et les dépose dans celles qui sont sous le seuil. Il faut prévoir une marge jusqu'au pic observé dans chaque zone (6 au nord, 7 au sud-ouest, 3 au sud-est).

Nos données donnent les départs, pas le nombre de vélos présents dans chaque station : on ne peut pas savoir quelles stations seront vides à 8 h. Il faudrait collecter le stock de vélos par station.

## Q4 – Cette prévision tient-elle les jours particuliers ?

### Méthode

J'appelle **jour particulier** un jour qui s'écarte du fonctionnement habituel : le week-end, un jour férié, une météo inhabituelle. Avec nos données, seul le week-end peut être testé directement.

J'ai repris les prévisions de la Q3 faites par validation croisée (chaque ligne est prévue par un modèle qui ne l'a pas vue), puis comparé la semaine et le week-end. Sans dates, je ne peux pas repérer les jours fériés : j'ai donc simulé un jour inconnu, en entraînant un modèle seulement sur la semaine pour prévoir le week-end.

### Résultats

- **Station par station**, la prévision ne fait pas mieux que la moyenne, ni en semaine ni le week-end.
- **Par zone, le week-end** : 11,6 départs prévus pour 11 observés, alors que la moyenne en prévoit 17,4. La prévision tient, car le modèle a vu des week-ends.
- **Un jour jamais vu** : un modèle appris seulement en semaine prévoit 20 départs le week-end pour 11. Le modèle perd en fiabilité face à un fonctionnement qu'il n'a pas appris ; des difficultés similaires pourraient apparaître les jours fériés.
- **La météo** n'est connue que sur les trajets : on ne peut pas tester la prévision les jours de pluie.
- **Les jours chargés** ne se définissent pas à l'avance : la prévision ne peut pas anticiper un pic, et c'est justement là qu'on en a besoin.

### Recommandation

Garder une marge jusqu'au pic observé par zone, puisque la prévision ne voit pas venir les jours chargés.

Collecter des trajets datés sur plusieurs mois, avec la météo du jour, pour tester la prévision les jours fériés et les jours de pluie.

Relier les trajets aux abonnés, avec un identifiant anonymisé (RGPD), pour repérer les usagers réguliers et prévoir leurs trajets.

## Outils utilisés

- Python
- Pandas
- NumPy
- Matplotlib
- Seaborn
- Scikit-learn
- Jupyter Notebook
- Git et GitHub
