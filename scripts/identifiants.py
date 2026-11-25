import getpass
import os


def recuperer_identifiants(utilisateur_arg=None):
    utilisateur(
        utilisateur_arg or os.environ.get("NET_USER") or input("Utilisateur SSH : ")
    )
    mot_de_passe = os.environ.get("NET_PASSWORD") or getpass.getpass(
        "Mot de passe SSH : "
    )
    return utilisateur, mot_de_passe  
