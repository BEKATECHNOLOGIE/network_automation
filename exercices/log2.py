import logging

logging.basicConfig(
    level=logging.DEBUG,
    format="%(asctime)s | %(levelname)s | %(message)s | %(funcName)s",
    datefmt="%Y-%m-%d %H:%M:%S",
)

logging.info("Connexion à R1 en cours")
logging.error("R3 injoignable")