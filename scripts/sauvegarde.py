from datetime import datetime
from pathlib import Path


def horodatage():

    return datetime.now().strftime("%Y%m%d_%H%M%S")


def sauvegarder_config(connexion, nom, dossier_run):

    try:
        config = connexion.send_command("show running-config")
    except Exception as erreur:
        return None, f"lecture impossible : {type(erreur).__name__}"

    if "hostname" not in config:
        return None, "sortie inattendue (pas de 'hostname')"

    chemin = Path(dossier_run) / f"{nom}.cfg"
    try:
        chemin.write_text(config + "\n", encoding="utf-8")
    except OSError as erreur:
        return None, f"écriture impossible : {erreur}"

    return chemin, None
