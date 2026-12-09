"""
Module utilisateur.py
Gestion du profil de l'utilisateur.

Le profil est stocké dans un dictionnaire de la forme :
{
    "prenom": "Nadine",
    "nom": "Nadou",
    "age": 20,
    "courriel": "nadine.nadou@email.com"
}

Toutes les fonctions reçoivent le dictionnaire utilisateur en paramètre
et le modifient directement (un dictionnaire est mutable en Python).
"""


def saisir_texte(message):
    """Demande un texte non vide à l'utilisateur et le retourne."""
    texte = input(message).strip()
    while texte == "":
        print("Erreur : ce champ ne peut pas être vide.")
        texte = input(message).strip()
    return texte


def saisir_age(message):
    """Demande un âge (entier entre 1 et 120) et le retourne."""
    while True:
        saisie = input(message).strip()
        if saisie.isdigit() and 1 <= int(saisie) <= 120:
            return int(saisie)
        print("Erreur : l'âge doit être un nombre entier entre 1 et 120.")


def courriel_valide(courriel):
    """Vérification simple d'un courriel : un seul @ et un point après le @."""
    if courriel.count("@") != 1:
        return False
    partie_locale, domaine = courriel.split("@")
    return partie_locale != "" and "." in domaine and not domaine.startswith(".") \
        and not domaine.endswith(".")


def saisir_courriel(message):
    """Demande un courriel valide et le retourne."""
    courriel = input(message).strip()
    while not courriel_valide(courriel):
        print("Erreur : courriel invalide (exemple : nom@domaine.com).")
        courriel = input(message).strip()
    return courriel


def saisir_utilisateur(utilisateur):
    """Saisit toutes les informations de l'utilisateur dans le dictionnaire."""
    print("\n--- Saisie du profil utilisateur ---")
    utilisateur["prenom"] = saisir_texte("Prénom : ")
    utilisateur["nom"] = saisir_texte("Nom : ")
    utilisateur["age"] = saisir_age("Âge : ")
    utilisateur["courriel"] = saisir_courriel("Courriel : ")
    print("Profil enregistré.")


def profil_existe(utilisateur):
    """Retourne True si le profil contient les quatre informations."""
    for cle in ["prenom", "nom", "age", "courriel"]:
        if cle not in utilisateur:
            return False
    return True


def afficher_utilisateur(utilisateur):
    """Affiche les informations de l'utilisateur."""
    if not profil_existe(utilisateur):
        print("Aucun profil utilisateur n'a encore été saisi.")
        return
    print("\n--- Profil utilisateur ---")
    print("Prénom   :", utilisateur["prenom"])
    print("Nom      :", utilisateur["nom"])
    print("Âge      :", utilisateur["age"])
    print("Courriel :", utilisateur["courriel"])


def modifier_utilisateur(utilisateur):
    """
    Modifie les informations de l'utilisateur.
    Si l'utilisateur appuie sur Entrée sans rien écrire,
    l'ancienne valeur est conservée.
    """
    if not profil_existe(utilisateur):
        print("Aucun profil à modifier. Veuillez d'abord saisir le profil.")
        saisir_utilisateur(utilisateur)
        return

    print("\n--- Modification du profil (Entrée = garder la valeur actuelle) ---")

    prenom = input("Prénom [" + utilisateur["prenom"] + "] : ").strip()
    if prenom != "":
        utilisateur["prenom"] = prenom

    nom = input("Nom [" + utilisateur["nom"] + "] : ").strip()
    if nom != "":
        utilisateur["nom"] = nom

    while True:
        age = input("Âge [" + str(utilisateur["age"]) + "] : ").strip()
        if age == "":
            break
        if age.isdigit() and 1 <= int(age) <= 120:
            utilisateur["age"] = int(age)
            break
        print("Erreur : l'âge doit être un nombre entier entre 1 et 120.")

    while True:
        courriel = input("Courriel [" + utilisateur["courriel"] + "] : ").strip()
        if courriel == "":
            break
        if courriel_valide(courriel):
            utilisateur["courriel"] = courriel
            break
        print("Erreur : courriel invalide (exemple : nom@domaine.com).")

    print("Profil modifié.")
