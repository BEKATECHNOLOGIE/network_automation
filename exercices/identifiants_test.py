import getpass
import os

utilisateur = os.environ.get("NET_USER")
mot_de_passe = os.environ.get("NET_PASSWORD")

print(f"Utilisateur trouvé : {utilisateur}")
print(f"Mot de passe trouvé : {mot_de_passe is not None}")

if utilisateur is None:
    utilisateur = input("Utilisateur SSH : ")
if mot_de_passe is None:
    mot_de_passe = getpass.getpass("Mot de passe SSH : ")

print(f"Utilisateur retenu : {utilisateur}")
print(f"Longueur du mot de passe : {len(mot_de_passe)}")