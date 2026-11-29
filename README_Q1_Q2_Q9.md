# Projet Datamining – Citycycle

**Auteur :** Reyane Ahmed  
**Questions traitées :** Q1, Q2 et Q9

## Nettoyage des données

Avant de commencer les analyses, j'ai vérifié les fichiers des stations et des trajets.

Le fichier des trajets contenait initialement 760 lignes. Après suppression de 60 doublons, il reste 700 trajets exploitables.

Trois distances négatives ont été corrigées grâce aux coordonnées des stations et trois durées aberrantes de 1 440 minutes ont été remplacées par des valeurs manquantes.

Les températures et les types d'abonnement manquants ont été conservés afin de ne pas inventer de données. Les fichiers d'origine n'ont pas été modifiés.

## Q1 – Déséquilibre des stations

### Méthode

J'ai calculé le nombre de départs et d'arrivées pour chaque station, puis la différence entre les deux.

J'ai ensuite divisé ce solde par la capacité de chaque station afin de pouvoir comparer des stations de tailles différentes.

Les trajets ont également été regroupés par quartier et par tranche horaire.

La corrélation de Spearman a été utilisée pour étudier le lien entre le déséquilibre relatif et le nombre d'interventions.

### Résultats

- Les gares représentent 15 % des stations et concentrent 33,85 % des interventions.
- Les quartiers de bureaux présentent un solde moyen négatif de 0,29 mouvement par station entre 7 h et 9 h.
- Les stations ST246, ST303 et ST294 méritent une surveillance particulière.

### Recommandation

Vérifier la répartition des interventions et suivre les stations prioritaires pendant quatre semaines.

Si les besoins des gares le permettent, un scénario de réallocation pourrait libérer environ 158 interventions mensuelles, soit 22,17 % du total.

L'absence de données de stock et de dates précises ne permet cependant pas de confirmer que les déséquilibres sont systématiques.

## Q2 – Facteurs d'utilisation

### Méthode

J'ai comparé les trajets selon les jours, les horaires, la météo et les types de quartiers.

Pour la météo, j'ai calculé la vitesse apparente à partir de la distance et de la durée des trajets valides.

J'ai utilisé le test de Mann-Whitney pour comparer les vitesses sous pluie et hors pluie, puis le test de Kruskal-Wallis pour comparer les mouvements par station entre les quartiers.

Ces tests ne nécessitent pas de supposer une distribution normale des données.

### Résultats

- Les heures de pointe enregistrent environ deux fois plus de trajets par heure.
- La fréquentation journalière est environ 37 % plus faible le week-end.
- La vitesse apparente médiane passe de 10,56 km/h sans pluie à 9,61 km/h sous la pluie, soit une diminution de 9 %.
- Le test de Kruskal-Wallis donne une p-value de 0,353. Aucune différence significative entre les types de quartiers n'est démontrée.

Les comparaisons temporelles supposent une exposition uniforme des jours et des heures.

### Recommandation

Renforcer la disponibilité des vélos entre 7 h et 9 h et entre 16 h et 19 h.

Il serait également intéressant d'adapter la maintenance et la sécurité des vélos aux conditions météorologiques.

Les données disponibles ne permettent pas de mesurer directement l'effet de la pluie sur le nombre total de déplacements.

## Q9 – Expansion géographique

### Méthode

J'ai représenté les stations, les départs et les arrivées sur une carte à partir des coordonnées fournies en kilomètres.

J'ai ensuite calculé la distance euclidienne entre chaque station et sa plus proche voisine.

Une grille de 500 mètres a été utilisée pour identifier les zones éloignées des stations existantes. Les points proches des limites de la carte ont été exclus pour réduire les effets de bord.

### Résultats

- Distance médiane au plus proche voisin : 152 mètres.
- Distance maximale au plus proche voisin : environ 1,44 km.
- 18 stations sont éloignées de plus de 500 mètres de leur plus proche voisine.
- Le Nord-Ouest et le Sud-Est constituent des secteurs intéressants à étudier.

### Recommandation

Tester une station temporaire de 10 bornes pendant quatre semaines avant d'investir dans une installation définitive.

Une zone mal desservie ne signifie pas nécessairement qu'une demande existe. Une étude complémentaire sur la population et les déplacements serait nécessaire.

## Outils utilisés

- Python
- Pandas
- NumPy
- Matplotlib
- SciPy
- Jupyter Notebook
- Git et GitHub