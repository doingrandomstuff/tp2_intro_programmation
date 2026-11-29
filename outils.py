import json
import os
FICHIER = "magasin.json"

def donnees_vides():
    return {"produits": {}, "ventes": [], "prochain_produit": 1, "prochaine_vente": 1}

def charger_donnees():
    if not os.path.exists(FICHIER):
        return donnees_vides()
    try:
        with open(FICHIER, "r", encoding="utf-8") as f:
            return json.load(f)         # the counter comes back with the data
    except (OSError, json.JSONDecodeError):
        print("Erreur : magasin.json est invalide, fichier non modifié.")
        return None

def sauvegarder(donnees):
    json_str = json.dumps(donnees, indent=4)
    with open("magasin.json", "w") as f:
        f.dump(json_str)

