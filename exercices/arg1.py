import argparse

parser = argparse.ArgumentParser(description="Exercice argparse")
parser.add_argument("routeur", help="Nom du routeur (ex. R1)")
parser.add_argument("--commande", default="show ip ospf neighbor",
                    help="Commande à envoyer")
parser.add_argument("--repetitions", type=int, default=1,
                    help="Nombre de répétitions")
parser.add_argument("--verbeux", action="store_true",
                    help="Affiche plus de détails")

args = parser.parse_args()
print(f"Routeur : {args.routeur}")
print(f"Commande : {args.commande}")
print(f"Répétitions : {args.repetitions}")
print(f"Verbeux : {args.verbeux}")