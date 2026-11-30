# Projet Datamining – Citycycle

**Auteur :** Ba Hadiza Hamidou  
**Questions traitées :** Q7 et Q8  
**Notebook :** `notebooks/Q7_Q8_stations.ipynb`

## Nettoyage des données

Le fichier des stations (140 lignes) ne contient ni valeur manquante ni doublon. Le fichier des abonnés (500 lignes) non plus.

Le fichier des trajets contenait 760 lignes. Après suppression de 60 doublons exacts, il reste 700 trajets.

Le script commun du groupe (`src/nettoyage.py`) recalcule les 3 distances négatives à partir de la position des deux stations, et remplace les 3 durées de 1 440 minutes (24 h) par NaN, car ces valeurs sont impossibles. Je garde ces 6 trajets, comme le reste du groupe, car mon clustering n'utilise ni la durée ni la distance, et leurs stations et leurs heures sont valides. Il reste donc **700 trajets**.

Les 14 températures manquantes ont été remplacées par la médiane, car elle n'est pas tirée par les valeurs extrêmes, contrairement à la moyenne. Les 14 types d'abonnement manquants ont été remplacés par « inconnu », pour ne pas inventer d'information. J'ai préféré remplir plutôt que supprimer, pour ne pas perdre de trajets réels.

Toutes les stations des trajets existent bien dans le fichier des stations.

## Q7 – Les types de stations

### Méthode

J'ai d'abord calculé, pour chaque station, le nombre de départs et d'arrivées, puis :
- la **différence** (arrivées − départs) : négative si la station se vide, positive si elle se remplit ;
- la **fréquentation** (départs + arrivées).

La somme des différences vaut 0, ce qui confirme le calcul : chaque vélo qui part d'une station arrive dans une autre.

J'ai ajouté la part des départs le matin (7 h à 9 h) et l'après-midi (15 h à 17 h). Ces plages sont centrées sur les deux pics du graphique des départs par heure.

Le K-Means utilise 7 variables : fréquentation, différence, part du matin, part de l'après-midi, capacité, altitude et interventions par mois. Je n'ai pas gardé les départs et les arrivées seuls, car la fréquentation et la différence sont calculées à partir d'eux : ce serait compter deux fois la même information. Je n'ai pas gardé la longitude et la latitude, car je cherche des stations qui ont un usage similaire, pas un endroit similaire.

J'ai standardisé les variables car `capacite` et `altitude_m` ont de grands chiffres et auraient écrasé les autres, puisque K-Means calcule des distances.

Le coude de l'inertie n'est pas net et la silhouette hésite entre 3, 5 et 7 (0,139, 0,139 et 0,135). Quand les indices hésitent, le métier tranche : j'ai choisi **k = 3**, car avec 5 ou 7 on obtient de petits groupes (9 et 11 stations), et 3 groupes sont plus simples à utiliser pour le rééquilibrage.

### Résultats

- **Départ du matin (69 stations) :** un tiers de leurs départs a lieu entre 7 h et 9 h. Ce sont les plus grandes stations ; elles se remplissent l'après-midi. Surtout des bureaux et des quartiers résidentiels.
- **Gares (16 stations, dont 13 gares) :** environ 12,6 interventions par mois, soit trois fois plus que les autres. Ce sont des stations petites, un peu plus hautes que les autres, et les moins utilisées.
- **Départ de l'après-midi (55 stations) :** près de la moitié de leurs départs a lieu entre 15 h et 17 h. Surtout des bureaux et des universités.

Les bureaux sont dans deux groupes : c'est donc l'heure de départ qui distingue les groupes, pas le type de quartier.

Les groupes sont peu séparés (silhouette d'environ 0,14) : ce sont des tendances, pas des règles strictes. Sur la carte, les trois groupes sont présents dans toutes les zones : ils dépendent de l'usage, pas de l'emplacement.

## Q8 – Une politique de rééquilibrage par type

### Méthode

Pour chaque groupe, j'ai calculé heure par heure la différence entre arrivées et départs, puis je l'ai additionnée par moment de la journée (matin, midi, après-midi, soir).

### Résultats

Sur l'ensemble du fichier :
- **Départ du matin :** perd des vélos le matin (−18), en reçoit beaucoup l'après-midi (+53), et finit avec un surplus (+29).
- **Départ de l'après-midi :** en reçoit le matin (+31), en perd beaucoup l'après-midi (−54), et finit en manque (−14).
- **Gares :** perdent des vélos le matin (−13) et le midi (−12), puis en récupèrent un peu le soir (−15 au total).

Les vélos font donc un aller-retour entre les deux premiers groupes dans la journée. Ces chiffres sont des totaux sur tout le fichier, pas des volumes par jour : la période de collecte est inconnue.

Sur les 69 stations « Départ du matin », 14 perdent 2 vélos ou plus le matin.

### Recommandation

- **Gares :** apporter des vélos avant 7 h, puis vers 11 h.
- **Départ de l'après-midi :** apporter des vélos avant 15 h.
- **Départ du matin :** retirer le surplus le soir, et s'en servir pour les deux autres groupes.

Le passage de 7 h concerne les 16 gares et les 14 stations « Départ du matin » qui perdent le plus de vélos le matin, soit **30 stations au lieu de 140** (environ 79 % d'arrêts en moins). Ces 14 stations sont une liste de départ à surveiller : avec si peu de trajets par station, il faudra confirmer avec des données datées qu'elles perdent des vélos chaque matin.

C'est un scénario théorique : on suppose qu'aujourd'hui l'équipe passe dans les 140 stations le matin.

Il n'y a pas besoin d'acheter de vélos : le problème n'est pas leur nombre, mais leur répartition dans la journée.

## Outils utilisés

- Python
- Pandas
- NumPy
- Matplotlib
- Scikit-learn
- Jupyter Notebook
- Git et GitHub