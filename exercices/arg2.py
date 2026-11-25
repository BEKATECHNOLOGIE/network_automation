import argparse
import sys
from pathlib import Path

RACINE = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(RACINE / "scripts"))

from inventaire import charger_inventaire

parser = argparse.ArgumentParser(description="Choix des équipements")
parser.add_argument("--inventaire", type=Path,
                    default=RACINE / "configs" / "inventaire.json",
                    help="Chemin du fichier d'inventaire")
parser.add_argument("--routeurs", nargs="+",
                    help="Noms à traiter (par défaut : tous)")
parser.add_argument("--niveau", choices=["DEBUG", "INFO", "WARNING"],
                    default="INFO", help="Niveau d'affichage")
parser.add_argument("--utilisateur" ,help="utilisateur SSH:")

args = parser.parse_args()

equipements = charger_inventaire(args.inventaire)

if args.routeurs:
    equipements = [e for e in equipements if e["nom"] in args.routeurs]

print(f"Niveau : {args.niveau}")
print(f"Utilisateur:{args.utilisateur}")
print(f"{len(equipements)} équipement(s) retenu(s) :")
for e in equipements:
    print(f" - {e['nom']} ({e['ip']})")