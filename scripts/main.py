import getpass
from pathlib import Path

from inventaire import charger_inventaire
from connexion import se_connecter
from journalisation import configurer_logs
from sauvegarde import horodatage, sauvegarder_config
from bilan import creer_entree, ecrire_bilan_csv, resumer
#le code si fonctionne correctement

RACINE = Path(__file__).resolve().parent.parent


def main():
    logger = configurer_logs(RACINE / "logs")
    equipements = charger_inventaire(RACINE / "configs" / "inventaire.json")

    utilisateur = input("Utilisateur SSH : ")
    mot_de_passe = getpass.getpass("Mot de passe SSH : ")

    instant = horodatage()
    dossier_run = RACINE / "backups" / instant
    dossier_run.mkdir(parents=True, exist_ok=True)
    logger.info(f"Début de l'exécution {instant}")

    bilan = []

    for e in equipements:
        nom = e["nom"]
        logger.info(f"{nom} : connexion à {e['ip']}")
        connexion, erreur = se_connecter(e, utilisateur, mot_de_passe)

        if erreur:
            logger.error(f"{nom} : connexion échouée ({erreur})")
            bilan.append(creer_entree(e, "ECHEC_CONNEXION", erreur))
            continue

        try:
            chemin, erreur = sauvegarder_config(connexion, nom, dossier_run)
            if erreur:
                logger.error(f"{nom} : sauvegarde échouée ({erreur})")
                bilan.append(creer_entree(e, "ECHEC_SAUVEGARDE", erreur))
                continue

            logger.info(f"{nom} : sauvegarde OK ({chemin.name})")

            bilan.append(creer_entree(e, "OK", chemin.name))
        finally:
            connexion.disconnect()

    chemin_bilan, erreur = ecrire_bilan_csv(
        bilan, RACINE / "rapports" / f"bilan_{instant}.csv"
    )
    if erreur:
        logger.error(f"Bilan non écrit : {erreur}")
    else:
        logger.info(f"Bilan écrit : {chemin_bilan.name}")

    ok, echecs = resumer(bilan)
    logger.info(f"===== BILAN : {ok} OK, {echecs} échec(s) =====")
    for ligne in bilan:
        logger.info(f"{ligne['equipement']} : {ligne['statut']} {ligne['detail']}")


if __name__ == "__main__":
    main()
