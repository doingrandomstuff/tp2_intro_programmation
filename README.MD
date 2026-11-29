# TP2 Magasin : Project plan

Console application in Python 3, data saved in one JSON file.
Team of 2. Submission on the 30th at 12:00, live demo in class on 30 November.

## Data structure (identical everywhere)

```python
donnees = {
    "produits": {},          # {"1": {"nom": "Stylo", "prix": 1.5, "quantite": 10}}
    "ventes": [],            # list of sales
    "prochain_produit": 1,   # counter for product ids
    "prochaine_vente": 1     # counter for sale ids
}
```

One sale:

```python
{
    "id": 1,
    "date": "29/11/2026 14:30",
    "total": 11.0,
    "lignes": [
        {"produit_id": "1", "nom": "Stylo", "quantite": 3,
         "prix_unitaire": 1.5, "sous_total": 4.5}
    ]
}
```

Product ids are strings because JSON only accepts text keys.

## Files

### magasin.json
* Created at the first save, loaded at startup
* Contains products, sales and the two id counters
* One single file, so a sale (stock update plus history entry) is saved in one write and never partially

### main.py
* Loads the data once at startup, stops without touching the file if it is invalid
* Menu in a `while` loop: 1 add product, 2 catalogue, 3 restock, 4 register a sale, 5 sales history, 0 quit
* Handles invalid menu choices
* Calls the functions of the other files and passes them `donnees`

### produits.py
* `ajout_produit(donnees)`
* `afficher_catalogue(donnees)`
* `reapprovisionner(donnees)`

### ventes.py
* `construire_panier(donnees)`
* `enregistrer_vente(donnees)`
* `afficher_historique(donnees)`

### outils.py (shared helpers)
* `charger_donnees()` and `sauvegarder(donnees)`
* `lire_texte`, `lire_entier`, `lire_prix`, `confirmer`

### Dependencies (one direction only)
* `main.py` imports `produits`, `ventes`, `outils`
* `produits.py` imports `outils`
* `ventes.py` imports `outils`

## Task list

### Step 0: Setup
* [ ] Create the project folder with the 4 empty `.py` files
* [ ] Agree on the data structure above

### Step 1: outils.py
* [ ] `lire_texte(message)`: non empty text
* [ ] `lire_entier(message, minimum)`: integer with a minimum
* [ ] `lire_prix(message)`: float above 0
* [ ] `confirmer(message)`: OUI/NON, returns True or False
* [ ] Test each validator alone with good and bad inputs
* [ ] `charger_donnees()`: empty data if no file, `None` if the file is invalid
* [ ] `sauvegarder(donnees)`: write to a temp file, then `os.replace`, with `try/except`
* [ ] Test: save, check the JSON, reload, break the file by hand and check it is not overwritten

### Step 2: produits.py
* [ ] `ajout_produit(donnees)`: validate, add, increment the counter, save
* [ ] `afficher_catalogue(donnees)`: `for` loop showing id, name, price, stock
* [ ] `reapprovisionner(donnees)`: existing id, quantity above 0, update stock, save
* [ ] Test: add 2 products, display, restock one, check `magasin.json`

### Step 3: main.py (Question 1 complete)
* [ ] Load the data at startup and stop if the result is `None`
* [ ] `afficher_menu()` and a `while` loop until the user enters 0
* [ ] Handle invalid menu choices
* [ ] Connect options 1, 2 and 3
* [ ] Test: close and relaunch, products and stock must still be there

### Step 4: ventes.py (Question 2)
* [ ] `construire_panier(donnees)`: `while` loop, dict `{id: quantite}`, checks for unknown id, invalid quantity, and stock minus what is already in the cart
* [ ] `enregistrer_vente(donnees)`: subtotals and total, summary, OUI/NON, then reduce stock and add the sale in one save
* [ ] Empty cart or NON changes nothing
* [ ] `afficher_historique(donnees)`: list (id, date, total), then lines of a selected sale
* [ ] Connect options 4 and 5 in `main.py`
* [ ] Test: sell 2 products, try a quantity above stock, check stock after the sale, restart and check the history

### Step 5: Deliverables
* [ ] Run the demo scenario and keep `magasin.json` (at least 2 products and 1 sale)
* [ ] Screenshots with captions: add 2 products, catalogue, invalid input, restock, sale of 2 products, refused sale, history, stock after sale, restart, JSON content
* [ ] Table of at least 10 tests (number, scenario, input, expected, observed, pass or fail)
* [ ] Word report: title page, team, group, date, Python version, function organization, screenshots, work split and difficulties
* [ ] Comments in the code and run instructions

## Suggested tests for the table
1. Empty product name
2. Price equal to 0
3. Price entered as letters
4. Negative initial quantity
5. Restock with an unknown id
6. Restock with quantity 0
7. Sale with an unknown product id
8. Sale with a quantity above stock
9. Same product added twice to the cart, total above stock
10. Empty cart
11. Answering NON at the confirmation
12. Invalid menu choice
13. Restart the program, data still present
14. Corrupted `magasin.json`, file not overwritten

## Work split suggestion
* Member A: Steps 1 to 3 (`outils.py`, `produits.py`, `main.py`)
* Member B: Step 4 (`ventes.py`) and the report template with the test table
* Together: integration, demo rehearsal, screenshots, final report

Both members must be able to explain every function, since the teacher can question each of them individually.