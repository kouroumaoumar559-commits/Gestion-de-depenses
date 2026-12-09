"""
Programme principal - Gestion des dépenses personnelles.
Étape 1 : gestion du profil utilisateur.
"""

import utilisateur


def main():
    # Le profil de l'utilisateur est stocké dans un dictionnaire
    profil = {}

    utilisateur.saisir_utilisateur(profil)
    utilisateur.afficher_utilisateur(profil)
    utilisateur.modifier_utilisateur(profil)
    utilisateur.afficher_utilisateur(profil)


main()
