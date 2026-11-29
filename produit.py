

def ajout_produit():
    produit_nom = ""
    while produit_nom == "":
        nom = input("Nom du produit: ")
        if nom.strip() == "":
            print("Le nom ne peut pas être vide.")
        return nom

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

    product_id = f"P{next_id:02d}"
    product_details[product_id]={   "nom":nom,
                                    "prix":prix,
                                    "quantite":qte
                                }

    print(product_details)