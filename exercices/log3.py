import logging

logging.basicConfig(
    filename="logs/test.log",
    encoding="utf-8",
    level=logging.DEBUG,
    format="%(asctime)s | %(levelname)s | %(message)s",
    datefmt="%Y-%m-%d %H:%M:%S",
)

logging.info("Début du test")
logging.warning("R2 répond lentement")
logging.error("R3 injoignable")