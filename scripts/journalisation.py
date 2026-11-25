import logging
from datetime import datetime
from pathlib import Path


def configurer_logs(dossier_logs):
    dossier = Path(dossier_logs)
    dossier.mkdir(parents=True, exist_ok=True)

    logger = logging.getLogger("automatisation")
    if logger.handlers:
        return logger
    logger.setLevel(logging.DEBUG)

    formatage = logging.Formatter(
        "%(asctime)s | %(levelname)s | %(message)s",
        datefmt="%Y-%m-%d %H:%M:%S",
    )

    ecran = logging.StreamHandler()
    ecran.setLevel(logging.INFO)
    ecran.setFormatter(formatage)

    nom_fichier = datetime.now().strftime("automatisation_%Y%m%d_%H%M%S.log")
    fichier = logging.FileHandler(dossier / nom_fichier, encoding="utf-8")
    fichier.setLevel(logging.DEBUG)
    fichier.setFormatter(formatage)

    logger.addHandler(ecran)
    logger.addHandler(fichier)
    return logger
