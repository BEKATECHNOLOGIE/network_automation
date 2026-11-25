def lire_nombre(texte):
    try:
        print(int(texte))
    except ValueError:
        print(f"Erreur : la valeur saisie n'est pas un nombre valide.")
lire_nombre("42")  # Affiche : 42