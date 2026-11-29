# data

import json
import os
import shutil

mainfile = "magasin.json"
tempfile = "magasin_temp.json"

# sauvegarder dans le fichier principal depuis un fichier temporaire
def sauvegarder_sauvegarde_principale():
    try:
        with open(tempfile,"r") as temp:
            json.load(temp)
    except (FileNotFoundError, json.JSONDecodeError):
        print("Erreur de sauvegarde: fichier temporaire invalide")
        print("La sauvegarde ne sera pas modifiée.")
    else:
        shutil.copyfile(tempfile,mainfile)
        os.remove(tempfile)


def charger_sauvegarde_principale():
    donnees = {}

    if not os.path.exists(mainfile) or os.path.getsize(mainfile) == 0:
        donnees = init_structure_vide()
        with open(mainfile, "w") as f:
            json.dump(donnees,f)
    else:
        try:
            with open(mainfile, "r") as f:
                donnees = json.load(f) 

        except json.JSONDecodeError:
            print("Sauvegarde invalide. Vérifiez le fichier de sauvegarde.")
            raise json.JSONDecodeError

    with open(tempfile, "w") as temp:
        json.dump(donnees, temp)

    return donnees

# sauvegarder un dictionnaire "d"
def sauvegarder(d):
    if type(d) != type({}):
        raise TypeError("d doit être un dictionnaire")

    with open(tempfile, "w") as file:
        json.dump(d, file) # écriture dans fichier magasin_temp.json

    print("Sauvegarde réussie")


 # lire le fichier et charger les données (d = charger())
def charger():
    d = {}  

    try:
        with open(tempfile, "r") as file:
            d = json.load(file)

    except (OSError, json.JSONDecodeError): # fichier invalide/vide
        print("Aucune sauvegarde valide trouvée.")
        d = charger_sauvegarde_principale()

    return d


# créer la structure vide si ya aucune données existantes
def init_structure_vide():
    return {
        "produits": {},
        "historique": {},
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