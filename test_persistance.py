"""
Scénarios de tests du module persistance.py.
Exécution : python test_persistance.py

Les tests utilisent un fichier temporaire (test_donnees.json)
pour ne pas toucher au vrai fichier donnees.json.
"""

import os
import persistance
import depenses as dep

FICHIER_TEST = "test_donnees.json"


def nettoyer():
    """Supprime le fichier de test s'il existe."""
    if os.path.exists(FICHIER_TEST):
        os.remove(FICHIER_TEST)


def test_fichier_absent():
    print("\n=== Test 1 : démarrage sans fichier (première utilisation) ===")
    nettoyer()
    assert persistance.charger_utilisateur(FICHIER_TEST) == {}
    assert persistance.charger_depenses(FICHIER_TEST) == []
    print("-> Réussi")


def test_utilisateur():
    print("\n=== Test 2 : sauvegarde puis lecture du profil utilisateur ===")
    nettoyer()
    profil = {"prenom": "Nadine", "nom": "Nadou", "age": 20,
              "courriel": "nadine.nadou@email.com"}
    assert persistance.sauvegarder_utilisateur(profil, FICHIER_TEST)
    assert os.path.exists(FICHIER_TEST)
    assert persistance.charger_utilisateur(FICHIER_TEST) == profil
    print("-> Réussi")


def test_depenses():
    print("\n=== Test 3 : sauvegarde puis rechargement des dépenses ===")
    nettoyer()
    liste = []
    dep.ajouter_depense(liste, 45.50, "Transport", "2026-12-01", "Essence")
    dep.ajouter_depense(liste, 120.00, "Alimentation", "2026-12-02", "Épicerie")
    assert persistance.sauvegarder_depenses(liste, FICHIER_TEST)
    rechargee = persistance.charger_depenses(FICHIER_TEST)
    assert rechargee == liste
    assert rechargee[1]["description"] == "Épicerie"
    print("-> Réussi")


def test_les_deux_sont_conserves():
    print("\n=== Test 4 : sauvegarder les dépenses ne doit pas effacer le profil ===")
    nettoyer()
    profil = {"prenom": "Ali", "nom": "Martin", "age": 25, "courriel": "ali@email.com"}
    persistance.sauvegarder_utilisateur(profil, FICHIER_TEST)
    liste = []
    dep.ajouter_depense(liste, 10.0, "Divers", "2026-12-03", "Test")
    persistance.sauvegarder_depenses(liste, FICHIER_TEST)
    assert persistance.charger_utilisateur(FICHIER_TEST) == profil
    assert persistance.charger_depenses(FICHIER_TEST) == liste
    print("-> Réussi")


def test_simulation_redemarrage():
    print("\n=== Test 5 : simulation fermeture / réouverture du programme ===")
    nettoyer()
    # 1re exécution : on ajoute des dépenses et on sauvegarde
    liste = []
    dep.ajouter_depense(liste, 45.50, "Transport", "2026-12-01", "Essence")
    dep.ajouter_depense(liste, 120.00, "Alimentation", "2026-12-02", "Épicerie")
    persistance.sauvegarder_tout({"prenom": "Nadine", "nom": "Nadou", "age": 20,
                                  "courriel": "nadine.nadou@email.com"},
                                 liste, FICHIER_TEST)
    # 2e exécution : on recharge, on ajoute une dépense, le numéro continue
    liste2 = persistance.charger_depenses(FICHIER_TEST)
    nouvelle = dep.ajouter_depense(liste2, 5.0, "Loisirs", "2026-12-04", "Café")
    assert nouvelle["numero"] == 3
    assert dep.montant_total(liste2) == 170.5
    print("-> Réussi")


def test_fichier_corrompu():
    print("\n=== Test 6 : fichier JSON corrompu ===")
    with open(FICHIER_TEST, "w", encoding="utf-8") as fichier:
        fichier.write("{ ceci n'est pas du JSON")
    assert persistance.charger_depenses(FICHIER_TEST) == []
    assert persistance.charger_utilisateur(FICHIER_TEST) == {}
    print("-> Réussi")


test_fichier_absent()
test_utilisateur()
test_depenses()
test_les_deux_sont_conserves()
test_simulation_redemarrage()
test_fichier_corrompu()
nettoyer()
print("\nTous les tests du module persistance sont réussis.")
