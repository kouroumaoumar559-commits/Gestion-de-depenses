"""
Module persistance.py
Sauvegarde et chargement des données dans un fichier JSON.

Le fichier a la structure suivante :
{
    "utilisateur": { "prenom": ..., "nom": ..., "age": ..., "courriel": ... },
    "depenses": [ { "numero": 1, "montant": 45.5, ... }, ... ]
}
"""

import json
import os

# Fichier de données utilisé par défaut : donnees.json, placé dans le même
# dossier que ce module (peu importe le dossier d'où le programme est lancé)
DOSSIER_PROJET = os.path.dirname(os.path.abspath(__file__))
NOM_FICHIER = "donnees.json"
FICHIER_DONNEES = os.path.join(DOSSIER_PROJET, NOM_FICHIER)


def lire_fichier(nom_fichier):
    """
    Lit tout le contenu du fichier JSON et le retourne sous forme de dictionnaire.
    Si le fichier n'existe pas ou est illisible, retourne un dictionnaire vide
    de la forme {"utilisateur": {}, "depenses": []}.
    """
    donnees = {"utilisateur": {}, "depenses": []}
    if not os.path.exists(nom_fichier):
        return donnees
    try:
        with open(nom_fichier, "r", encoding="utf-8") as fichier:
            contenu = json.load(fichier)
    except (json.JSONDecodeError, OSError):
        print("Attention : le fichier", nom_fichier, "est illisible. Données ignorées.")
        return donnees
    if isinstance(contenu, dict):
        if isinstance(contenu.get("utilisateur"), dict):
            donnees["utilisateur"] = contenu["utilisateur"]
        if isinstance(contenu.get("depenses"), list):
            donnees["depenses"] = contenu["depenses"]
    return donnees


def ecrire_fichier(donnees, nom_fichier):
    """Écrit le dictionnaire de données dans le fichier JSON. Retourne True si réussi."""
    try:
        with open(nom_fichier, "w", encoding="utf-8") as fichier:
            # ensure_ascii=False garde les accents lisibles (ex. « Épicerie »)
            json.dump(donnees, fichier, indent=4, ensure_ascii=False)
        return True
    except OSError:
        print("Erreur : impossible d'écrire dans le fichier", nom_fichier)
        return False


def sauvegarder_utilisateur(utilisateur, nom_fichier=FICHIER_DONNEES):
    """Sauvegarde le profil utilisateur dans le fichier JSON (les dépenses sont conservées)."""
    donnees = lire_fichier(nom_fichier)
    donnees["utilisateur"] = utilisateur
    return ecrire_fichier(donnees, nom_fichier)


def charger_utilisateur(nom_fichier=FICHIER_DONNEES):
    """Lit le profil utilisateur à partir du fichier JSON et le retourne (dictionnaire)."""
    return lire_fichier(nom_fichier)["utilisateur"]


def sauvegarder_depenses(depenses, nom_fichier=FICHIER_DONNEES):
    """Sauvegarde la liste des dépenses dans le fichier JSON (le profil est conservé)."""
    donnees = lire_fichier(nom_fichier)
    donnees["depenses"] = depenses
    return ecrire_fichier(donnees, nom_fichier)


def charger_depenses(nom_fichier=FICHIER_DONNEES):
    """
    Recharge la liste des dépenses à partir du fichier JSON.
    Appelée automatiquement au démarrage du programme.
    """
    return lire_fichier(nom_fichier)["depenses"]


def sauvegarder_tout(utilisateur, depenses, nom_fichier=FICHIER_DONNEES):
    """Sauvegarde le profil et les dépenses en une seule écriture."""
    donnees = {"utilisateur": utilisateur, "depenses": depenses}
    return ecrire_fichier(donnees, nom_fichier)
