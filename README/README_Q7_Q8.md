# Projet Datamining – Citycycle

**Auteur :**  
**Questions traitées :** Q7 et Q8  
**Notebook :** `notebooks/Q7_Q8_stations.ipynb`

## Nettoyage des données

Le fichier des stations (140 lignes) ne contient ni valeur manquante ni doublon. Le fichier des abonnés (500 lignes) non plus.

Le fichier des trajets contenait 760 lignes. Après suppression de 60 doublons exacts, il reste 700 trajets.

J'ai ensuite retiré 6 trajets impossibles : 3 avec une distance négative et 3 d'une durée de 1 440 minutes (24 h), sûrement une valeur par défaut. Je les retire car j'utilise les horaires et les flux des trajets. Il reste **694 trajets**. Les autres parties gardent ces trajets, car elles n'utilisent pas la durée.

Les 14 températures manquantes ont été remplacées par la médiane, peu sensible aux valeurs extrêmes. Les 14 types d'abonnement manquants ont été remplacés par « inconnu », pour ne pas inventer d'information. J'ai préféré remplir plutôt que supprimer, pour ne pas perdre de trajets réels.

Toutes les stations des trajets existent bien dans le fichier des stations.

## Q7 – Les types de stations

### Méthode

J'ai d'abord calculé, pour chaque station, le nombre de départs et d'arrivées, puis :
- la **différence** (arrivées − départs) : négative si la station se vide, positive si elle se remplit ;
- la **fréquentation** (départs + arrivées).

La somme des différences vaut 0, ce qui confirme le calcul : chaque vélo qui part d'une station arrive dans une autre.

J'ai ajouté la part des départs le matin (7 h à 9 h) et en fin d'après-midi (15 h à 17 h). Ces plages sont centrées sur les deux pics du graphique des départs par heure.

Le K-Means utilise 7 variables : fréquentation, différence, part du matin, part de l'après-midi, capacité, altitude et interventions par mois. Je n'ai pas gardé les départs et les arrivées seuls, car la fréquentation et la différence sont calculées à partir d'eux. Les variables sont standardisées, pour qu'elles aient toutes le même poids.

Le coude de l'inertie n'est pas net. Le score de silhouette a deux pics : k = 3 (0,138) et k = 7 (0,144). J'ai choisi **k = 3**, car avec k = 7 un groupe ne contient que 5 stations, trop peu pour définir une stratégie.

### Résultats

- **Départ du matin (69 stations) :** un tiers de leurs départs a lieu entre 7 h et 9 h. Ce sont les plus grandes stations ; elles se remplissent l'après-midi. Surtout des bureaux et des quartiers résidentiels.
- **Gares (17 stations, dont 13 gares) :** environ 12 interventions par mois, soit trois fois plus que les autres. Ce sont des stations petites, situées en hauteur, et les moins utilisées.
- **Départ de l'après-midi (54 stations) :** près de la moitié de leurs départs a lieu entre 15 h et 17 h. Surtout des bureaux et des universités.

Les groupes sont peu séparés (silhouette d'environ 0,14) : ce sont des tendances, pas des règles strictes. Sur la carte, les trois groupes sont présents dans toutes les zones : ils dépendent de l'usage, pas de l'emplacement.

## Q8 – Une politique de rééquilibrage par type

### Méthode

Pour chaque groupe, j'ai calculé heure par heure la différence entre arrivées et départs, puis je l'ai additionnée par moment de la journée (matin, midi, après-midi, soir).

### Résultats

Sur l'ensemble du fichier :
- **Départ du matin :** perd des vélos le matin (−18), en reçoit beaucoup l'après-midi (+52), et finit avec un surplus (+29).
- **Départ de l'après-midi :** en reçoit le matin (+30), en perd beaucoup l'après-midi (−57), et finit en manque (−19).
- **Gares :** perdent des vélos le matin (−12) et le midi (−11), puis en récupèrent un peu le soir (−10 au total).

Les vélos font donc un aller-retour entre les deux premiers groupes dans la journée. Ces chiffres sont des totaux sur tout le fichier, pas des volumes par jour : la période de collecte est inconnue.

Sur les 69 stations « Départ du matin », 14 perdent 2 vélos ou plus le matin.

### Recommandation

- **Gares :** apporter des vélos avant 7 h, puis vers 11 h.
- **Départ de l'après-midi :** apporter des vélos avant 15 h.
- **Départ du matin :** retirer le surplus le soir, et s'en servir pour les deux autres groupes.

Le passage de 7 h concerne les 17 gares et les 14 stations « Départ du matin » qui perdent le plus de vélos le matin, soit 31 stations au lieu de 140. Ces 14 stations sont une liste de départ à surveiller : avec si peu de trajets par station, il faudra confirmer avec des données datées qu'elles perdent des vélos chaque matin.

Il n'y a pas besoin d'acheter de vélos : le problème n'est pas leur nombre, mais leur répartition dans la journée.

## Outils utilisés

- Python
- Pandas
- NumPy
- Matplotlib
- Scikit-learn
- Jupyter Notebook
- Git et GitHub
