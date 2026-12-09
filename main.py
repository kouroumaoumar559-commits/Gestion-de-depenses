"""
Programme principal - Gestion des dépenses personnelles.
Étape 3 : menu interactif.
"""

import utilisateur
import depenses


def afficher_menu():
    """Affiche le menu principal."""
    print("\n===== Gestion des dépenses personnelles =====")
    print("1. Gérer le profil utilisateur")
    print("2. Ajouter une dépense")
    print("3. Modifier une dépense")
    print("4. Supprimer une dépense")
    print("5. Afficher toutes les dépenses")
    print("6. Rechercher une dépense")
    print("7. Filtrer les dépenses")
    print("8. Afficher les statistiques")
    print("9. Sauvegarder les données")
    print("0. Quitter")


def menu_profil(profil):
    """Sous-menu de gestion du profil utilisateur."""
    print("\n--- Profil utilisateur ---")
    print("1. Saisir le profil")
    print("2. Afficher le profil")
    print("3. Modifier le profil")
    print("0. Retour")
    choix = input("Votre choix : ").strip()
    if choix == "1":
        utilisateur.saisir_utilisateur(profil)
    elif choix == "2":
        utilisateur.afficher_utilisateur(profil)
    elif choix == "3":
        utilisateur.modifier_utilisateur(profil)
    elif choix == "0":
        return
    else:
        print("Choix invalide.")


def rechercher(liste_depenses):
    """Demande un numéro et affiche la dépense correspondante."""
    numero = depenses.saisir_numero("Numéro de la dépense à rechercher : ")
    indice = depenses.rechercher_depense(liste_depenses, numero)
    if indice == -1:
        print("Aucune dépense ne porte le numéro " + str(numero) + ".")
    else:
        print("Dépense trouvée (indice " + str(indice) + " dans la liste) :")
        depenses.afficher_depense(liste_depenses[indice])


def main():
    # Le profil de l'utilisateur est stocké dans un dictionnaire
    profil = {}
    # Les dépenses sont stockées dans une liste de dictionnaires
    liste_depenses = []

    choix = ""
    # Le programme continue tant que l'utilisateur ne choisit pas 0
    while choix != "0":
        afficher_menu()
        choix = input("Votre choix : ").strip()

        if choix == "1":
            menu_profil(profil)
        elif choix == "2":
            depenses.saisir_depense(liste_depenses)
        elif choix == "3":
            depenses.saisir_modification(liste_depenses)
        elif choix == "4":
            depenses.saisir_suppression(liste_depenses)
        elif choix == "5":
            depenses.afficher_depenses(liste_depenses)
        elif choix == "6":
            rechercher(liste_depenses)
        elif choix == "7":
            depenses.menu_filtres(liste_depenses)
        elif choix == "8":
            depenses.afficher_statistiques(liste_depenses)
        elif choix == "9":
            print("La sauvegarde sera disponible à l'étape 4.")
        elif choix == "0":
            print("Au revoir !")
        else:
            print("Choix invalide : veuillez entrer un nombre entre 0 et 9.")


main()
