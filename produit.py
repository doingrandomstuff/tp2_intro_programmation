from outils import *

def ajout_produit():
    donnees = charger()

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

    produit_prix = safe_cast(input("Prix Unitaire: "),float,0)
    while produit_prix <= 0 :
        produit_prix = safe_cast(input("Entrer un prix valid: "),float,0)
    else:
        print(f"Le prix du produit {produit_nom} est: {produit_prix}")

    produit_quantite = safe_cast(input("Quantite initial: "),int,0)
    while produit_quantite <= 0 :
        produit_quantite = safe_cast(input("Entrer une quantite valid: "),int,0)
    else:
        print("Quantite: ",produit_quantite)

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

def afficher_catalogue():
    donnees = charger()

    produits = donnees["produits"]

    if not produits:
        print("Le catalogue est vide.")
        print("\n\n")
        return

    print("ID | Nom | Prix unitaire | Quantité")
    print("-" * 50)

    for produit_id, produit in produits.items():
        print(
            f"{produit_id} | "
            f"{produit['nom']} | "
            f"{produit['prix']:.2f} | "
            f"{produit['quantite']}"
        )

def reapprovisionner():
    donnees = charger()
    
    produits = donnees["produits"]

    if not produits:
        print("Aucun produit dans le catalogue.")
        return

    for produit_id, produit in produits.items():
        print(
            f"{produit_id} | "
            f"{produit['nom']} | "
            f"{produit['prix']:.2f} | "
            f"{produit['quantite']}"
        )
    produit_id = input("ID du produit à réapprovisionner : ").strip().upper()

    if produit_id not in produits:
        print("ID de produit introuvable.")
        return

    while True:
        quantite_ajoutee = safe_cast(input("Quantité à ajouter : "),int,-1)
        if quantite_ajoutee > 0:
            break
        print("La quantité doit être entière et supérieure à zéro.")

    produit = produits[produit_id]
    produit["quantite"] += quantite_ajoutee

    sauvegarder(donnees)
    print(
        f"Stock mis à jour : {produit['nom']} "
        f"({produit['quantite']} en stock)."
    )