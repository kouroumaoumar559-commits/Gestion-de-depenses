"""
Scénarios de tests du module utilisateur.py.
Exécution : python test_utilisateur.py

Pour simuler le clavier, on remplace temporairement la fonction input()
par une fonction qui retourne des réponses préparées à l'avance.
"""

import builtins
import utilisateur


def simuler_saisies(reponses):
    """Remplace input() par une fonction qui renvoie les réponses une à une."""
    reponses = list(reponses)

    def faux_input(message=""):
        reponse = reponses.pop(0)
        print(message + reponse)
        return reponse

    builtins.input = faux_input


def test_saisie_normale():
    print("\n=== Test 1 : saisie normale du profil ===")
    profil = {}
    simuler_saisies(["Nadine", "Nadou", "20", "nadine.nadou@email.com"])
    utilisateur.saisir_utilisateur(profil)
    assert profil == {"prenom": "Nadine", "nom": "Nadou", "age": 20,
                      "courriel": "nadine.nadou@email.com"}
    print("-> Réussi")


def test_saisie_avec_erreurs():
    print("\n=== Test 2 : saisie avec erreurs (champ vide, âge et courriel invalides) ===")
    profil = {}
    simuler_saisies(["", "Nadine", "Nadou", "abc", "-5", "200", "20",
                     "nadine", "nadine@email", "nadine@email.com"])
    utilisateur.saisir_utilisateur(profil)
    assert profil["prenom"] == "Nadine"
    assert profil["age"] == 20
    assert profil["courriel"] == "nadine@email.com"
    print("-> Réussi")


def test_affichage():
    print("\n=== Test 3 : affichage d'un profil vide puis d'un profil rempli ===")
    utilisateur.afficher_utilisateur({})
    utilisateur.afficher_utilisateur({"prenom": "Nadine", "nom": "Nadou", "age": 20,
                                      "courriel": "nadine.nadou@email.com"})
    print("-> Réussi")


def test_modification_partielle():
    print("\n=== Test 4 : modification partielle (Entrée = garder la valeur) ===")
    profil = {"prenom": "Nadine", "nom": "Nadou", "age": 20,
              "courriel": "nadine.nadou@email.com"}
    simuler_saisies(["", "Diallo", "21", ""])
    utilisateur.modifier_utilisateur(profil)
    assert profil == {"prenom": "Nadine", "nom": "Diallo", "age": 21,
                      "courriel": "nadine.nadou@email.com"}
    print("-> Réussi")


def test_modification_valeurs_invalides():
    print("\n=== Test 5 : modification avec âge et courriel invalides ===")
    profil = {"prenom": "Nadine", "nom": "Nadou", "age": 20,
              "courriel": "nadine.nadou@email.com"}
    simuler_saisies(["", "", "vingt", "22", "pas-un-courriel", "n.nadou@uqtr.ca"])
    utilisateur.modifier_utilisateur(profil)
    assert profil["age"] == 22
    assert profil["courriel"] == "n.nadou@uqtr.ca"
    print("-> Réussi")


def test_modification_sans_profil():
    print("\n=== Test 6 : modification alors qu'aucun profil n'existe ===")
    profil = {}
    simuler_saisies(["Ali", "Martin", "25", "ali@email.com"])
    utilisateur.modifier_utilisateur(profil)
    assert utilisateur.profil_existe(profil)
    print("-> Réussi")


def test_courriel_valide():
    print("\n=== Test 7 : validation des courriels ===")
    assert utilisateur.courriel_valide("a@b.com")
    assert not utilisateur.courriel_valide("ab.com")
    assert not utilisateur.courriel_valide("a@@b.com")
    assert not utilisateur.courriel_valide("@b.com")
    assert not utilisateur.courriel_valide("a@bcom")
    print("-> Réussi")


input_original = builtins.input
test_saisie_normale()
test_saisie_avec_erreurs()
test_affichage()
test_modification_partielle()
test_modification_valeurs_invalides()
test_modification_sans_profil()
test_courriel_valide()
builtins.input = input_original
print("\nTous les tests du module utilisateur sont réussis.")
