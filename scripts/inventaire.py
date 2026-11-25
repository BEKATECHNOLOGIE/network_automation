import json


def charger_inventaire(chemin):
    with open(chemin, "r", encoding="utf-8") as f:
        data = json.load(f)
    return data["equipements"]


def trouver_par_nom(equipements, nom):
    for e in equipements:
        if e["nom"] == nom:
            return e
    return None
