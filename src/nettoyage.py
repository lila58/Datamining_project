
import pandas as pd
import numpy as np


def nettoyer_trajets(trajets, stations):
    df = trajets.copy()

    # Supprimer les doublons
    df = df.drop_duplicates()

    # Récupérer les coordonnées des stations
    coords = stations.set_index("station_id")

    # Corriger les distances négatives
    for i in df[df["distance_km"] < 0].index:
        depart = coords.loc[df.loc[i, "station_depart"]]
        arrivee = coords.loc[df.loc[i, "station_arrivee"]]

        dx = arrivee["longitude_km"] - depart["longitude_km"]
        dy = arrivee["latitude_km"] - depart["latitude_km"]

        df.loc[i, "distance_km"] = round(np.sqrt(dx**2 + dy**2), 2)

    # Neutraliser les durées aberrantes
    df.loc[df["duree_min"] >= 1440, "duree_min"] = np.nan

    return df


if __name__ == "__main__":
    stations = pd.read_csv("data/Citycycle_stations.csv")
    trajets = pd.read_csv("data/Citycycle_trajets.csv")

    print("Nombre de stations :", len(stations))
    print("Trajets avant nettoyage :", len(trajets))
    print("Doublons :", trajets.duplicated().sum())
    print("Distances négatives :", (trajets["distance_km"] < 0).sum())
    print("Durées aberrantes :", (trajets["duree_min"] >= 1440).sum())

    trajets_propres = nettoyer_trajets(trajets, stations)

    print("Trajets après nettoyage :", len(trajets_propres))
    print("Valeurs manquantes :")
    print(trajets_propres.isna().sum())