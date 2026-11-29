import produit
import vente
from outils import *
donnees = charger()

if donnees is None:
    donnees = init_structure_vide()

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
        produit.ajout_produit(donnees)
    elif choix == 2:
        produit.afficher_catalogue()
    elif choix == 3:
        produit.reapprovisionner()
    elif choix == 4:
        vente.enregistrer_vente()
    elif choix == 5:
        vente.historique()
    elif choix == 0:
        print("Programme terminé")
        sauvegarder_sauvegarde_principale()
        break