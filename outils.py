# data

import json
import os

filename = "magasin.json"

# sauvegarder un dictionnaire "d"
def sauvegarder(d):
    if type(d) != type({}):
        raise TypeError("d doit être un dictionnaire")

    with open(filename, "w") as file:
        json.dump(d, file) # écriture dans fichier magasin.json

    print("Sauvegarde réussie")


 # lire le fichier et charger les données (d = charger())
def charger():
    if not os.path.exists(FICHIER) or os.path.getsize(FICHIER) == 0:
        donnees = donnees_vides()
        sauvegarder(donnees)
        return donnees  # first run only
    try:
        with open(FICHIER, "r") as f:
            return json.load(f)  # the counter comes back with the data
    except (OSError, json.JSONDecodeError):
        print("Erreur : magasin.json est invalide, fichier non modifié.")
        return None


# créer la structure vide si ya aucune données existantes
def init_structure_vide():
    return {
        "produits": {},
        "ventes": [],
        "prochain_produit": 1,
        "prochaine_vente": 1
    }

# conversions

# utils pour input sécuritaire

# convertir valeur s en utilisant une fonction de conversion (int, float, etc)
# si une erreur se produit on retournera valeur_defaut
def safe_cast(s, fonction_conversion, valeur_defaut):
    try:
        return fonction_conversion(s)

    except ValueError:
        return valeur_defaut    

# afficher une liste avec espacement
# args et longueurs sont tuples

def print_liste(args,longueurs):
    print_str = ""

    for i in range(len(args)):
        string = str(args[i])
        longueur = longueurs[i]
        print_str = print_str + string.ljust(longueur)

        if i < len(args) - 1:
            print_str = print_str + " | "

    print(print_str)