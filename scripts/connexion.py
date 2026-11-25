from netmiko import ConnectHandler
from netmiko.exceptions import (
    NetmikoAuthenticationException,
    NetmikoTimeoutException,
)


def construire_parametres(equipement, utilisateur, mot_de_passe):
    return {
        "device_type": equipement["type"],
        "host": equipement["ip"],
        "username": utilisateur,
        "password": mot_de_passe,
    }


def se_connecter(equipement, utilisateur, mot_de_passe):
    parametres = construire_parametres(equipement, utilisateur, mot_de_passe)
    try:
        connexion = ConnectHandler(**parametres)
        return connexion, None
    except NetmikoAuthenticationException:
        return None, "authentification refusée (utilisateur ou mot de passe)"
    except NetmikoTimeoutException:
        return None, "équipement injoignable ou SSH non négocié (timeout)"
    except Exception as erreur:
        return None, f"erreur inattendue : {type(erreur).__name__}"
