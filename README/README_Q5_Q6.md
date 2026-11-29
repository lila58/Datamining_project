# Projet Datamining – Citycycle

**Auteur :**   
**Questions traitées :** Q5 et Q6  
**Notebook :** `notebooks/Q5_Q6_abonnes.ipynb`

## Nettoyage des données

Le fichier des abonnés contient 500 lignes et 7 colonnes.

Aucune valeur manquante, aucune ligne en double et aucun identifiant présent deux fois. L'identifiant a été vérifié à part, car deux lignes peuvent concerner le même abonné tout en différant d'une seule valeur.

Aucune valeur impossible : pas d'ancienneté nulle ou négative, pas de nombre de trajets négatif, pas de distance nulle, pas d'ancienneté de plus de 10 ans. Les unités sont cohérentes : une distance moyenne de 0,3 à 5,7 km correspond bien à du vélo en ville.

Aucune correction n'a donc été nécessaire.

## Q5 – Repérer les abonnés annuels qui ne renouvellent pas

### Méthode

J'ai créé une colonne cible qui vaut 1 si l'abonné n'a pas renouvelé, et 0 sinon.

J'ai gardé uniquement les abonnés annuels (360), car la question les vise et renouveler n'a pas le même sens pour un abonné mensuel. On retrouve bien 21,7 % de départs, le « un sur cinq » de l'énoncé.

J'ai ensuite comparé les partants et les fidèles : la moyenne de chaque variable dans chaque groupe, puis le taux de départ par tranche d'ancienneté, de nombre de trajets et de nombre d'incidents. Comme la cible vaut 0 ou 1, sa moyenne dans une tranche est directement un taux de départ.

### Résultats

- **Quand :** le risque de départ reste entre 23 et 27 % pendant les deux premières années, puis tombe à 11 % après 3 ans.
- **Signe 1, l'usage :** 31 % de départs chez les abonnés qui font 3 trajets par mois ou moins, contre 11 % au-delà de 15 trajets.
- **Signe 2, les incidents :** 18 % de départs sans incident, 50 % avec deux incidents (24 abonnés). Avec trois incidents, il n'y a que 3 abonnés : trop peu pour conclure.
- La distance moyenne ne distingue pas les deux groupes.

### Recommandation

Surveiller en priorité les abonnés de moins de trois ans qui roulent peu (3 trajets par mois ou moins) ou qui ont signalé au moins deux incidents, et les contacter avant la date de renouvellement.

## Q6 – Combien d'abonnés solliciter, et jusqu'à quel coût

### Méthode

J'ai utilisé les k plus proches voisins en classification, avec trois variables : ancienneté, trajets par mois et incidents signalés.

- **StandardScaler :** des mois et des incidents n'ont pas la même échelle, et le kNN additionne les distances.
- **make_pipeline :** la standardisation est refaite à chaque tour sur les seules données d'apprentissage, sans fuite.
- **StratifiedKFold (5 paquets) :** chaque paquet garde 22 % de départs.
- **L'AUC plutôt que la justesse :** répondre « reste » à tout le monde donnerait déjà 78 % de bonnes réponses.

Chaque abonné reçoit ensuite un risque estimé par un modèle qui ne l'a pas vu pendant l'apprentissage. On les trie du plus risqué au moins risqué, puis on trace la courbe de gain.

### Résultats

- Meilleur réglage : k = 51, AUC = 0,63 (écart-type d'environ 0,1). Le modèle place un partant au-dessus d'un fidèle dans 63 % des cas, contre 50 % au hasard : il est utile, mais modeste.
- En contactant les **119 abonnés les plus à risque** (un tiers des annuels), on touche la moitié des partants, contre 180 contacts au hasard.
- Parmi ces 119, 39 sont des partants. Si une relance sur deux réussit, environ 20 abonnés sont retenus.
- Avec un abonnement à 40 € par an, l'action est rentable tant qu'un contact coûte **moins de 6,55 €**.

Hypothèses : le sujet ne donne ni le prix de l'abonnement ni le taux de réussite d'une relance. Nous supposons 40 € par an et une relance sur deux réussie. Si ces chiffres changent, le seuil change aussi.

### Recommandation

Contacter les 119 abonnés les plus à risque, si un contact coûte moins de 6,55 €.

Toucher la moitié des partants n'est pas en retenir la moitié : avec une relance sur deux réussie, retenir réellement la moitié des partants demanderait de contacter presque tous les abonnés.

## Outils utilisés

- Python
- Pandas
- NumPy
- Matplotlib
- Scikit-learn
- Jupyter Notebook
- Git et GitHub
