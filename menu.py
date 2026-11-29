from produits import *
from outils import *
donnees = charger_donnees()

if donnees is None:
    donnees = donnees_vides()

#########    Main
while True:
    print("1. Ajouter un produit")
    print("2. Afficher le catalogue")
    print("3. Réapprovisionner")
    print("4. Enregistrer une vente")
    print("5. Historique des ventes")
    print("0. Quitter")

    while True:
        try:
            choix = int(input("Choix : "))
            break
        except ValueError:
            print("Veuillez entrer un numéro de menu.")

    if choix == 1:
        ajout_produit(donnees)
        sauvegarder(donnees)
    elif choix == 2:
        pass
    elif choix == 3:
        pass
    elif choix == 4:
        pass
    elif choix == 5:
        pass
    elif choix == 0:
        print("Programme terminé")
        #data.sauvegarder()
        break