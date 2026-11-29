from produit import *
import vente
from outils import *
donnees = charger()

if donnees is None:
    donnees = init_structure_vide()

#########    Main
while True:
    print("\n--------------MENU--------------\n")
    print("1. Ajouter un produit")
    print("2. Afficher le catalogue")
    print("3. Réapprovisionner")
    print("4. Enregistrer une vente")
    print("5. Historique des ventes")
    print("0. Quitter")

    while True:
        try:
            choix = int(input("\nChoix : "))
            break
        except ValueError:
            print("Veuillez entrer un numéro de menu.")

    if choix == 1:
        ajout_produit(donnees)
    elif choix == 2:
        afficher_catalogue(donnees)
    elif choix == 3:
        reapprovisionner(donnees)
    elif choix == 4:
        print("\n--------------VENTE--------------\n")
        vente.enregistrer_vente()
    elif choix == 5:
        vente.historique()
    elif choix == 0:
        print("Programme terminé")
        sauvegarder_sauvegarde_principale()
        break