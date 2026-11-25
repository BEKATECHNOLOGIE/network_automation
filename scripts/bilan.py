import csv
from datetime import datetime
from pathlib import Path

CHAMPS = ["horodatage", "equipement", "ip", "statut", "detail"]


def creer_entree(equipement, statut, detail=""):
    return {
        "horodatage": datetime.now().strftime("%Y-%m-%d %H:%M:%S"),
        "equipement": equipement["nom"],
        "ip": equipement["ip"],
        "statut": statut,
        "detail": detail,
    }


def ecrire_bilan_csv(bilan, chemin):

    chemin = Path(chemin)
    try:
        chemin.parent.mkdir(parents=True, exist_ok=True)
        with open(chemin, "w", newline="", encoding="utf-8-sig") as f:
            ecrivain = csv.DictWriter(f, fieldnames=CHAMPS, delimiter=";")
            ecrivain.writeheader()
            ecrivain.writerows(bilan)
    except OSError as erreur:
        return None, f"écriture impossible : {erreur}"
    return chemin, None


def resumer(bilan):
    ok = sum(1 for ligne in bilan if ligne["statut"] == "OK")
    return ok, len(bilan) - ok
