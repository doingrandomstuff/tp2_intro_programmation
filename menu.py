import outils
# import module_catalogue
import vente
from outils import safe_cast
#from produit import ajout_produit

#########    Variable

product_details = {}
next_id = 1


#########    Main
while True:
    print("1. Ajouter un produit")
    print("2. Afficher le catalogue")
    print("3. Réapprovisionner")
    print("4. Enregistrer une vente")
    print("5. Historique des ventes")
    print("0. Quitter")

    choix = safe_cast(input("Choix : "),int,10)

    if choix == 1:
        #ajout_produit()
        #next_id += 1
        pass

    elif choix == 2:
        pass
    elif choix == 3:
        pass
    elif choix == 4:
        vente.enregistrer_vente()
    elif choix == 5:
        vente.historique()
    elif choix == 0:
        print("Programme terminé")
        #data.sauvegarder()
        break
    else:
        print("Choix invalide.")