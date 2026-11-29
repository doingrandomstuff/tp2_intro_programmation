from outils import *

def ajout_produit(donnees):
    while True:
        produit_nom = input("Nom du produit : ").strip()

        if not produit_nom:
            print("Le nom ne peut pas être vide.")
            continue

        deja_utilise = any(
            produit["nom"].strip().casefold() == produit_nom.casefold()
            for produit in donnees["produits"].values()
        )

        if deja_utilise:
            print("Le nom du produit est déjà utilisé.")
            continue

        break

    produit_prix = int(input("Prix Unitaire: "))
    prix = 0
    while prix <= 0 :
        prix = float(input("Entrer un prix valid: "))
    else:
        print(f"Le prix du produit {produit_nom} est: {produit_prix}")

    qte = float(input("Quantite initial: "))
    while qte <= 0 :
        qte = int(input("Entrer une quantite valid: "))
    else:
        print("Quantite: ",qte)

    produit_details = {
        "nom": produit_nom,
        "prix": produit_prix,
        "quantite": produit_quantite
    }

    produit_id = f"P{donnees['prochain_produit']:02d}"
    donnees["produits"][produit_id] = produit_details
    donnees["prochain_produit"] += 1

    print(donnees)
    print("\n")
    sauvegarder(donnees)

def afficher_catalogue(donnees):
    produits = donnees["produits"]

    if not produits:
        print("Le catalogue est vide.")
        return

    print("ID | Nom | Prix unitaire | Quantité")
    print("-" * 50)

    for produit_id, produit in produits.items():
        print(
            f"{produit_id} | "
            f"{produit['nom']} | "
            f"{produit['prix']:.2f} | "
            f"{produit['quantite']:g}"
        )

afficher_catalogue(donnees)