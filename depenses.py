"""
Module depenses.py
Gestion des dépenses de l'utilisateur.

Les dépenses sont stockées dans une liste de dictionnaires.
Exemple d'une dépense :
{
    "numero": 1,
    "montant": 45.50,
    "categorie": "Transport",
    "date": "2026-12-01",
    "description": "Essence"
}
Les dates sont au format AAAA-MM-JJ. Ce format permet de comparer
deux dates directement comme des chaînes de caractères.
"""

from datetime import datetime


# ---------------------------------------------------------------------------
# Fonctions de validation et de saisie
# ---------------------------------------------------------------------------

def date_valide(texte):
    """Retourne True si le texte est une date réelle au format AAAA-MM-JJ."""
    try:
        datetime.strptime(texte, "%Y-%m-%d")
        return True
    except ValueError:
        return False


def convertir_montant(texte):
    """
    Convertit un texte en montant positif (float).
    Accepte la virgule comme séparateur décimal (ex. 45,50).
    Retourne None si le texte n'est pas un montant valide.
    """
    try:
        montant = float(texte.replace(",", "."))
    except ValueError:
        return None
    if montant <= 0:
        return None
    return round(montant, 2)


def saisir_montant(message):
    """Demande un montant strictement positif et le retourne."""
    montant = convertir_montant(input(message).strip())
    while montant is None:
        print("Erreur : le montant doit être un nombre positif (ex. 45.50).")
        montant = convertir_montant(input(message).strip())
    return montant


def saisir_date(message):
    """Demande une date au format AAAA-MM-JJ et la retourne."""
    date = input(message).strip()
    while not date_valide(date):
        print("Erreur : la date doit être au format AAAA-MM-JJ (ex. 2026-12-01).")
        date = input(message).strip()
    return date


def saisir_texte(message):
    """Demande un texte non vide et le retourne."""
    texte = input(message).strip()
    while texte == "":
        print("Erreur : ce champ ne peut pas être vide.")
        texte = input(message).strip()
    return texte


def saisir_numero(message):
    """Demande un numéro de dépense (entier positif) et le retourne."""
    saisie = input(message).strip()
    while not saisie.isdigit():
        print("Erreur : le numéro doit être un nombre entier positif.")
        saisie = input(message).strip()
    return int(saisie)


# ---------------------------------------------------------------------------
# Ajout, affichage et recherche
# ---------------------------------------------------------------------------

def prochain_numero(depenses):
    """Retourne le prochain numéro libre (le plus grand numéro + 1)."""
    plus_grand = 0
    for depense in depenses:
        if depense["numero"] > plus_grand:
            plus_grand = depense["numero"]
    return plus_grand + 1


def ajouter_depense(depenses, montant, categorie, date, description):
    """
    Crée une nouvelle dépense, l'ajoute à la liste et la retourne.
    Le numéro est attribué automatiquement.
    """
    depense = {
        "numero": prochain_numero(depenses),
        "montant": montant,
        "categorie": categorie,
        "date": date,
        "description": description
    }
    depenses.append(depense)
    return depense


def saisir_depense(depenses):
    """Demande les informations d'une dépense au clavier puis l'ajoute."""
    print("\n--- Ajout d'une dépense ---")
    montant = saisir_montant("Montant ($) : ")
    categorie = saisir_texte("Catégorie : ").capitalize()
    date = saisir_date("Date (AAAA-MM-JJ) : ")
    description = saisir_texte("Description : ")
    depense = ajouter_depense(depenses, montant, categorie, date, description)
    print("Dépense n°", depense["numero"], "ajoutée.")


def afficher_depense(depense):
    """Affiche une seule dépense sur une ligne."""
    print(str(depense["numero"]).rjust(4), "|",
          depense["date"], "|",
          depense["categorie"].ljust(15), "|",
          format(depense["montant"], ".2f").rjust(10), "$ |",
          depense["description"])


def afficher_depenses(depenses):
    """Affiche toutes les dépenses de la liste sous forme de tableau."""
    if len(depenses) == 0:
        print("Aucune dépense à afficher.")
        return
    print("\n  N° | Date       | Catégorie       |    Montant   | Description")
    print("-" * 70)
    for depense in depenses:
        afficher_depense(depense)
    print("-" * 70)
    print(len(depenses), "dépense(s).")


def rechercher_depense(depenses, numero):
    """
    Recherche une dépense à partir de son numéro.
    Retourne son indice dans la liste, ou -1 si elle n'existe pas.
    """
    for i in range(len(depenses)):
        if depenses[i]["numero"] == numero:
            return i
    return -1


# ---------------------------------------------------------------------------
# Suppression et modification
# ---------------------------------------------------------------------------

def supprimer_depense(depenses, numero):
    """
    Supprime la dépense qui porte ce numéro.
    Retourne True si la suppression a réussi, False sinon.
    """
    indice = rechercher_depense(depenses, numero)
    if indice == -1:
        return False
    depenses.pop(indice)
    return True


def modifier_depense(depenses, numero, montant, categorie, date, description):
    """
    Modifie la dépense qui porte ce numéro.
    Un paramètre égal à None signifie « ne pas modifier ce champ ».
    Retourne True si la modification a réussi, False sinon.
    """
    indice = rechercher_depense(depenses, numero)
    if indice == -1:
        return False
    depense = depenses[indice]
    if montant is not None:
        depense["montant"] = montant
    if categorie is not None:
        depense["categorie"] = categorie
    if date is not None:
        depense["date"] = date
    if description is not None:
        depense["description"] = description
    return True


def saisir_modification(depenses):
    """Demande le numéro d'une dépense et les nouvelles valeurs au clavier."""
    print("\n--- Modification d'une dépense ---")
    numero = saisir_numero("Numéro de la dépense à modifier : ")
    indice = rechercher_depense(depenses, numero)
    if indice == -1:
        print("Aucune dépense ne porte le numéro " + str(numero) + ".")
        return
    depense = depenses[indice]
    print("Dépense actuelle :")
    afficher_depense(depense)
    print("(Appuyez sur Entrée pour garder la valeur actuelle)")

    # Montant
    montant = None
    while True:
        saisie = input("Montant [" + format(depense["montant"], ".2f") + "] : ").strip()
        if saisie == "":
            break
        montant = convertir_montant(saisie)
        if montant is not None:
            break
        print("Erreur : le montant doit être un nombre positif.")

    # Catégorie
    categorie = input("Catégorie [" + depense["categorie"] + "] : ").strip()
    if categorie == "":
        categorie = None
    else:
        categorie = categorie.capitalize()

    # Date
    date = None
    while True:
        saisie = input("Date [" + depense["date"] + "] : ").strip()
        if saisie == "":
            break
        if date_valide(saisie):
            date = saisie
            break
        print("Erreur : la date doit être au format AAAA-MM-JJ.")

    # Description
    description = input("Description [" + depense["description"] + "] : ").strip()
    if description == "":
        description = None

    modifier_depense(depenses, numero, montant, categorie, date, description)
    print("Dépense n°", numero, "modifiée.")


def saisir_suppression(depenses):
    """Demande le numéro d'une dépense, une confirmation, puis la supprime."""
    print("\n--- Suppression d'une dépense ---")
    numero = saisir_numero("Numéro de la dépense à supprimer : ")
    indice = rechercher_depense(depenses, numero)
    if indice == -1:
        print("Aucune dépense ne porte le numéro " + str(numero) + ".")
        return
    afficher_depense(depenses[indice])
    confirmation = input("Confirmer la suppression (o/n) ? ").strip().lower()
    if confirmation == "o":
        supprimer_depense(depenses, numero)
        print("Dépense n°", numero, "supprimée.")
    else:
        print("Suppression annulée.")


# ---------------------------------------------------------------------------
# Filtres
# ---------------------------------------------------------------------------

def filtrer_par_periode(depenses, date_debut, date_fin):
    """Retourne les dépenses dont la date est entre date_debut et date_fin (inclus)."""
    resultat = []
    for depense in depenses:
        if date_debut <= depense["date"] <= date_fin:
            resultat.append(depense)
    return resultat


def filtrer_par_categorie(depenses, categorie):
    """Retourne les dépenses d'une catégorie (sans tenir compte des majuscules)."""
    resultat = []
    for depense in depenses:
        if depense["categorie"].lower() == categorie.lower():
            resultat.append(depense)
    return resultat


def filtrer_par_montant(depenses, montant_min, montant_max):
    """Retourne les dépenses dont le montant est entre montant_min et montant_max (inclus)."""
    resultat = []
    for depense in depenses:
        if montant_min <= depense["montant"] <= montant_max:
            resultat.append(depense)
    return resultat


def menu_filtres(depenses):
    """Affiche le sous-menu des filtres et affiche le résultat choisi."""
    print("\n--- Filtrer les dépenses ---")
    print("1. Par période")
    print("2. Par catégorie")
    print("3. Par montant")
    print("0. Retour")
    choix = input("Votre choix : ").strip()

    if choix == "1":
        debut = saisir_date("Date de début (AAAA-MM-JJ) : ")
        fin = saisir_date("Date de fin (AAAA-MM-JJ) : ")
        if debut > fin:
            print("Les dates ont été inversées (début après la fin).")
            debut, fin = fin, debut
        afficher_depenses(filtrer_par_periode(depenses, debut, fin))
    elif choix == "2":
        categorie = saisir_texte("Catégorie : ")
        afficher_depenses(filtrer_par_categorie(depenses, categorie))
    elif choix == "3":
        # Le minimum peut être 0 (ex. « toutes les dépenses de moins de 50 $ »)
        saisie = input("Montant minimum ($) [Entrée = 0] : ").strip()
        while saisie != "" and saisie != "0" and convertir_montant(saisie) is None:
            print("Erreur : le montant doit être un nombre positif ou 0.")
            saisie = input("Montant minimum ($) [Entrée = 0] : ").strip()
        if saisie == "" or saisie == "0":
            minimum = 0
        else:
            minimum = convertir_montant(saisie)
        maximum = saisir_montant("Montant maximum ($) : ")
        if minimum > maximum:
            print("Les montants ont été inversés (minimum plus grand que maximum).")
            minimum, maximum = maximum, minimum
        afficher_depenses(filtrer_par_montant(depenses, minimum, maximum))
    elif choix == "0":
        return
    else:
        print("Choix invalide.")


# ---------------------------------------------------------------------------
# Statistiques
# ---------------------------------------------------------------------------

def montant_total(depenses):
    """Retourne la somme des montants de toutes les dépenses."""
    total = 0
    for depense in depenses:
        total = total + depense["montant"]
    return round(total, 2)


def depense_moyenne(depenses):
    """Retourne le montant moyen d'une dépense (0 si la liste est vide)."""
    if len(depenses) == 0:
        return 0
    return round(montant_total(depenses) / len(depenses), 2)


def depense_plus_elevee(depenses):
    """Retourne la dépense (dictionnaire) au montant le plus élevé, ou None si la liste est vide."""
    if len(depenses) == 0:
        return None
    plus_elevee = depenses[0]
    for depense in depenses:
        if depense["montant"] > plus_elevee["montant"]:
            plus_elevee = depense
    return plus_elevee


def total_par_categorie(depenses):
    """
    Retourne un dictionnaire { catégorie : total des montants }.
    Exemple : {"Transport": 45.5, "Alimentation": 120.0}
    """
    totaux = {}
    for depense in depenses:
        categorie = depense["categorie"]
        if categorie in totaux:
            totaux[categorie] = totaux[categorie] + depense["montant"]
        else:
            totaux[categorie] = depense["montant"]
    for categorie in totaux:
        totaux[categorie] = round(totaux[categorie], 2)
    return totaux


def afficher_statistiques(depenses):
    """Affiche toutes les statistiques des dépenses."""
    print("\n--- Statistiques ---")
    if len(depenses) == 0:
        print("Aucune dépense : aucune statistique à afficher.")
        return
    print("Nombre de dépenses  :", len(depenses))
    print("Montant total       :", format(montant_total(depenses), ".2f"), "$")
    print("Dépense moyenne     :", format(depense_moyenne(depenses), ".2f"), "$")
    plus_elevee = depense_plus_elevee(depenses)
    print("Dépense la plus élevée :")
    afficher_depense(plus_elevee)
    print("Total par catégorie :")
    totaux = total_par_categorie(depenses)
    for categorie in totaux:
        print("  ", categorie.ljust(15), format(totaux[categorie], ".2f").rjust(10), "$")
