# Citycycle — Projet de datamining

Sujet 4 : vélos en libre-service. Citycycle exploite 1 800 vélos sur 140 stations. Neuf questions de la direction, une réponse chiffrée et une recommandation pour chacune.

**Équipe** : Ahmed Reyane (Q1, Q2, Q9) ·Ouedraogo Jalila (Q3, Q4) · Jack Byszewski (Q5, Q6) · Ba Hadiza Hamidou (Q7, Q8)

## Organisation du dépôt

```
data/            les trois fichiers CSV d'origine (non modifiés)
notebooks/       un notebook par partie
  01_Q1_desequilibres_stations.ipynb
  02_Q2_facteurs_usage.ipynb
  09_Q9_expansion_geographique.ipynb
  Q3_Q4.ipynb
  Q5_Q6_abonnes.ipynb
  Q7_Q8_stations.ipynb
src/nettoyage.py fonction de nettoyage utilisée par Q1, Q2, Q7, Q8 et Q9
README_*.md      le détail de la démarche de chaque partie
requirements.txt bibliothèques nécessaires
```

**Lancer le projet** : `pip install -r requirements.txt`, puis ouvrir les notebooks du dossier `notebooks/` et les exécuter de haut en bas.

## Nettoyage des données

| Fichier | Constat | Décision |
|---|---|---|
| Stations (140) | aucun doublon, aucune valeur manquante | gardé tel quel ; capacité convertie en entier |
| Trajets (760) | 60 doublons exacts | supprimés partout : 700 trajets |
| Trajets | 3 distances de −1 km, 3 durées de 1 440 min | toutes les parties gardent ces trajets, car le départ a bien eu lieu, et neutralisent seulement la valeur fausse quand elle est utilisée : 700 trajets partout |
| Trajets | 14 températures et 14 abonnements manquants | non inventés : laissés vides ; en Q7/Q8, température remplacée par la médiane et abonnement par « inconnu » |
| Trajets | pas de dates ; températures très différentes pour un même jour | plusieurs semaines mélangées : hypothèse d'une semaine représentative |
| Abonnés (500) | aucun doublon, aucune valeur impossible | gardé tel quel |

Chaque partie a nettoyé selon les colonnes qu'elle utilise. Aucune de ces décisions ne change les résultats à 8 h.

## Réponses aux neuf questions

### Q1 — Les stations à problème sont-elles toujours les mêmes, et à quelles heures ?
- **Méthode** : solde arrivées − départs par station, divisé par la capacité pour comparer les petites et les grandes stations ; regroupement par quartier et tranche horaire.
- **Conclusion** : les gares concentrent 34 % des interventions pour 15 % des stations ; les quartiers de bureaux perdent des vélos entre 7 h et 9 h. Sans stock ni dates, on ne peut pas confirmer que les mêmes stations posent problème chaque jour.
- **Recommandation** : suivre les stations prioritaires pendant quatre semaines ; une réallocation des interventions des gares pourrait en libérer environ 22 %.

### Q2 — Qu'est-ce qui pèse vraiment sur l'usage : la météo, le jour, l'emplacement ?
- **Méthode** : comparaison des trajets selon le jour, l'heure, la météo et le quartier.
- **Conclusion** : le jour et l'heure pèsent le plus (environ 37 % de trajets en moins le week-end, deux fois plus de trajets aux heures de pointe). La pluie ralentit un peu les trajets ; l'emplacement ne montre pas de différence nette.
- **Recommandation** : renforcer la disponibilité entre 7 h et 9 h et entre 16 h et 19 h.

### Q3 — Combien de trajets partiront de chaque station demain à 8 h ?
- **Méthode** : régression linéaire et kNN, comparés à la moyenne par validation croisée ; puis prévision par zone (K-Means sur la position, 3 zones) et par jour.
- **Conclusion** : station par station, aucun modèle ne bat la moyenne : les départs à 8 h sont trop rares et changent de station d'un jour à l'autre. Par zone et par jour, la régression devient utile (RMSE 1,27 contre 1,62 pour la moyenne) : de 4 départs le samedi à 13 le vendredi sur le réseau.
- **Recommandation** : une camionnette par zone, au moins 1 à 2 vélos par station avant 8 h, une marge jusqu'au pic observé par zone.

### Q4 — Cette prévision tient-elle les jours particuliers ?
- **Méthode** : comparaison semaine / week-end sur les prévisions de validation croisée, et test de résistance (modèle appris sans aucun week-end).
- **Conclusion** : elle tient le week-end (11,6 prévus pour 11), mais perd en fiabilité face à un jour jamais vu (20 pour 11) et ne peut pas anticiper un jour chargé. La météo ne peut pas être testée avec ces données.
- **Recommandation** : garder une marge les jours chargés ; collecter des trajets datés pour tester les jours fériés.

### Q5 — Au bout de combien de temps et à quels signes repérer un abonné annuel qui ne renouvelle pas ?
- **Méthode** : comparaison des abonnés annuels qui partent et qui restent (moyennes, taux de départ par tranche).
- **Conclusion** : le risque reste entre 23 et 27 % pendant les deux premières années, puis tombe à 11 %. Deux signes : peu de trajets (31 % de départs à 3 trajets par mois ou moins) et des incidents (50 % de départs avec deux incidents).

### Q6 — Combien d'abonnés solliciter pour en retenir la moitié, et à partir de quel coût ça ne vaut plus le coup ?
- **Méthode** : kNN en classification (k = 51, choisi par validation croisée, AUC de 0,63), puis courbe de gain.
- **Conclusion** : en contactant les 119 abonnés les plus à risque, on touche la moitié des partants (contre 180 au hasard). Avec un abonnement à 40 € et une relance sur deux réussie (hypothèses), l'action est rentable sous 6,55 € par contact.

### Q7 — Combien de types de stations existe-t-il, et qu'est-ce qui les caractérise ?
- **Méthode** : K-Means sur 7 variables standardisées (fréquentation, solde, part des départs le matin et l'après-midi, capacité, altitude, interventions) ; k = 3, car la silhouette hésite entre 3, 5 et 7 et k = 3 évite de trop petits groupes.
- **Conclusion** : trois types — « départ du matin » (69 stations), « départ de l'après-midi » (55), « gares » (16, environ 12,6 interventions par mois). Les groupes sont peu séparés (silhouette ≈ 0,14) : ce sont des tendances.

### Q8 — Quelle politique de rééquilibrage pour chaque type ?
- **Conclusion** : apporter des vélos avant 7 h et vers 11 h dans les gares, avant 15 h dans les stations « départ de l'après-midi », et retirer le surplus le soir des stations « départ du matin ». Le problème n'est pas le nombre de vélos mais leur répartition.
- **Recommandation** : un passage à 7 h ciblé sur 30 stations (les 16 gares et les 14 stations « départ du matin » qui perdent le plus de vélos) au lieu de 140, soit environ 79 % d'arrêts en moins ; scénario à confirmer avec des données datées.

### Q9 — Où ouvrir des stations ?
- **Méthode** : carte des départs et arrivées, distance de chaque station à sa plus proche voisine, grille pour repérer les zones peu desservies.
- **Conclusion** : le Nord-Ouest et le Sud-Est sont les secteurs à étudier. Une zone mal desservie ne prouve pas qu'une demande existe.
- **Recommandation** : tester une station temporaire de 10 bornes pendant quatre semaines avant d'investir.

## Synthèse stratégique et recommandations

Les différentes analyses montrent que Citycycle doit en priorité améliorer la gestion de son réseau existant avant d'engager de nouveaux investissements.

### 1. Optimiser le rééquilibrage des stations (Q1, Q7, Q8)

Les gares concentrent près de 34 % des interventions alors qu'elles représentent seulement 15 % des stations. Le clustering permet également d'identifier différents profils de stations et d'adapter les interventions à leurs caractéristiques.

Nous recommandons de mettre en place un suivi des stocks pendant quatre semaines et de tester une nouvelle répartition des interventions. Si les besoins réels des gares le permettent, environ 158 interventions mensuelles pourraient être réallouées, soit 22 % du total actuel.

### 2. Anticiper les périodes de forte demande (Q2, Q3, Q4)

Sous une hypothèse d'exposition uniforme, les heures de pointe enregistrent environ deux fois plus de trajets par heure. Les prévisions par zone sont également plus pertinentes que les prévisions individuelles par station dans notre échantillon.

Citycycle devrait renforcer la disponibilité des vélos entre 7 h et 9 h et entre 16 h et 19 h, en adaptant les interventions selon les jours et les zones géographiques.

### 3. Améliorer la fidélisation des abonnés (Q5, Q6)

Les abonnés qui utilisent peu le service ou signalent plusieurs incidents présentent un risque de non-renouvellement plus élevé.

Nous recommandons de cibler en priorité les 119 abonnés identifiés comme les plus à risque par le modèle, plutôt que de contacter les utilisateurs au hasard. Sous les hypothèses financières retenues, le coût d'une relance devrait rester inférieur à 6,55 € par contact.

### 4. Développer progressivement le réseau (Q9)

Le Nord-Ouest et le Sud-Est présentent des zones éloignées des stations existantes.

Avant d'investir dans de nouvelles infrastructures, nous proposons de tester une station temporaire de 10 bornes pendant quatre semaines et d'évaluer sa fréquentation par rapport aux stations existantes.

### Conclusion générale

Citycycle devrait d'abord améliorer la disponibilité de ses vélos, optimiser ses interventions et renforcer la fidélisation de ses abonnés. L'expansion du réseau doit ensuite être envisagée progressivement, en fonction des résultats obtenus.

La collecte de données datées, des stocks de vélos par station et des conditions météorologiques permettra de confirmer les recommandations et de mesurer leur efficacité.


## Limites communes

- Pas de dates : on ne sait pas sur combien de jours ou de semaines porte le fichier.
- Pas de stock de vélos par station : on ne peut pas savoir quelles stations sont vides à un moment donné.
- Peu de trajets par station : les résultats station par station sont fragiles ; les résultats par groupe ou par zone sont plus solides.

**Données à collecter en priorité** : le stock de vélos par station heure par heure, des trajets datés sur plusieurs mois, la météo par date.