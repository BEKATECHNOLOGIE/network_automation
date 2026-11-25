import logging

logger = logging.getLogger("exercice")
logger.setLevel(logging.DEBUG)

formatage = logging.Formatter(
    "%(asctime)s | %(levelname)s | %(message)s",
    datefmt="%Y-%m-%d %H:%M:%S",
)

ecran = logging.StreamHandler()
ecran.setLevel(logging.INFO)
ecran.setFormatter(formatage)

fichier = logging.FileHandler("logs/test2.log", encoding="utf-8")
fichier.setLevel(logging.DEBUG)
fichier.setFormatter(formatage)

logger.addHandler(ecran)
logger.addHandler(fichier)
try:
    resultat = 10 / 0
except ZeroDivisionError:
    logger.exception("Calcul impossible")