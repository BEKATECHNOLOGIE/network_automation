import sys
from pathlib import Path

RACINE = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(RACINE / "scripts"))

from journalisation import configurer_logs

logger = configurer_logs(RACINE / "logs")
logger.debug("message debug")
logger.info("R1 : connexion réussie")
logger.error("R3 : injoignable")