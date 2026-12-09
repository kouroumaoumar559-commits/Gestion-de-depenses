"""
Programme principal - Gestion des dépenses personnelles.
Étape 2 : utilisation des modules utilisateur.py et depenses.py.
"""

import utilisateur
import depenses


def main():
    # Le profil de l'utilisateur est stocké dans un dictionnaire
    profil = {}
    # Les dépenses sont stockées dans une liste de dictionnaires
    liste_depenses = []

    utilisateur.saisir_utilisateur(profil)
    utilisateur.afficher_utilisateur(profil)

    # Ajout de deux dépenses au clavier
    depenses.saisir_depense(liste_depenses)
    depenses.saisir_depense(liste_depenses)
    depenses.afficher_depenses(liste_depenses)

    # Recherche, filtres et statistiques
    numero = depenses.saisir_numero("Numéro de la dépense à rechercher : ")
    indice = depenses.rechercher_depense(liste_depenses, numero)
    if indice == -1:
        print("Dépense introuvable.")
    else:
        print("Dépense trouvée à l'indice", indice, ":")
        depenses.afficher_depense(liste_depenses[indice])

    depenses.afficher_statistiques(liste_depenses)


main()
