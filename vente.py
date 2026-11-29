import datetime
import outils
from outils import safe_cast
from outils import print_liste

def afficher_panier(panier):
    produits = outils.charger()["produits"]

    print_liste(("ID","Produit","Qte", "Prix unit. ($)", "Sous-total ($)"),(10,30,6,15,15))
    
    for id in panier:
        produit = produits[id]
    
        if produit:
            soustotal = produit["prix"] * panier[id]
            print_liste((id,produit["nom"],panier[id], produit["prix"], soustotal),(10,30,6,15,10))

    print("-" * 40)

def enregistrer_vente():
    panier = {}

    while True:
        print("1. Ajouter un produit au panier")
        print("2. Afficher le panier")
        print("3. Enregistrer la vente et quitter")
        print("0. Quitter (sans enregistrer)")

        choix = safe_cast(input("Choix : "),int,10)

        produits = outils.charger()["produits"]

        if choix == 1:
            id = input("Entrez le produit ID : ").strip().upper() # string type

            if id in produits:
                qte = safe_cast(input("Entrez la quantité : "),int,0)

                if qte > 0:
                    stock = produits[id]["quantite"]
                    qte_totale = qte

                    if id in panier:
                        qte_totale += panier[id]
                        print("Quantité déjà au panier :", panier[id])
                    else:
                        print("Quantité déjà au panier : 0")

                    print("Quantité après l'ajout :",qte_totale)

                    if qte_totale > stock:
                        print("La quantité dépasse le stock.")
                    else:
                        panier[id] = qte_totale
                        print("Produit",produits[id]["nom"],"x",qte,"ajouté au panier.")
                else:
                    print("Quantité invalide.")
            else:
                print("Ce produit n'existe pas.")
        elif choix == 2:
            print("---------------- Panier ----------------")

            afficher_panier(panier)
        elif choix == 3:
            if len(panier) == 0:
                print("Le panier est actuellement vide.")
            else:
                data = outils.charger()
                total = 0
                date = datetime.date.today().strftime("%Y-%m-%d")

                for id in panier:
                    produit = produits[id]
                    total += produit["prix"] * panier[id]

                historique = data["historique"]
                prochaine_vente = data["prochaine_vente"]

                # recapitulatif

                print("------------------ Recapitulatif --------------------")
                print("Vente ID :",prochaine_vente)
                print("Date :",date)
                print("Total :",total)
                print("Articles:")
                afficher_panier(panier)

                choix = input("Voulez-vous enregistrer cette vente ? (O/N): ").lower()

                while choix != "o" and choix != "n":
                    print("Choix invalide. Entrez O pour oui ou N pour non.")
                    choix = input("Voulez-vous enregistrer cette vente ? (O/N)").lower()

                if choix == "o":
                    vente = {
                        "date": date,
                        "total": total,
                        "articles": panier
                    }

                    historique[prochaine_vente] = vente

                    for id in panier:
                        data["produits"][id]["quantite"] -= panier[id] # diminuer le stock

                    data["prochaine_vente"] += 1

                    outils.sauvegarder(data)
                elif choix == "n":
                    print("La vente n'a pas été enregistrée.")
                    break
        elif choix == 0:
            break
        else:
            print("Choix invalide.")

def historique():
    data = outils.charger()

    print("------------------ Historique de ventes --------------------")
    print_liste(("Vente #", "Date", "Total ($)"), (10,10,15))

    for id in data["historique"]:
        date = data["historique"][id]["date"]
        total = data["historique"][id]["total"]

        print_liste((id,date,total),(10,10,15))

    print("-" * 40) 

    while True:
        print("Entrez un numéro de vente pour afficher des détails.")
        print("Entrez 'q' pour quitter.")
        choix = input("# de vente : ")

        if choix == "q":
            break
        else:
            if choix in data["historique"]:
                print("-" * 40)
                print("Numéro de vente :",choix)
                print("Date de vente :",data["historique"][choix]["date"])
                print("Total de vente :", data["historique"][choix]["total"], "$")

                print("Articles:")
                afficher_panier(data["historique"][choix]["articles"])
            else:
                print("Vente non trouvée.")