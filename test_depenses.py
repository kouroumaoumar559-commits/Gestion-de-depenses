"""
Scénarios de tests du module depenses.py.
Exécution : python test_depenses.py
"""

import builtins
import depenses as dep


def simuler_saisies(reponses):
    """Remplace input() par une fonction qui renvoie les réponses une à une."""
    reponses = list(reponses)

    def faux_input(message=""):
        reponse = reponses.pop(0)
        print(message + reponse)
        return reponse

    builtins.input = faux_input


def liste_exemple():
    """Crée une liste de dépenses utilisée par plusieurs tests."""
    liste = []
    dep.ajouter_depense(liste, 45.50, "Transport", "2026-12-01", "Essence")
    dep.ajouter_depense(liste, 120.00, "Alimentation", "2026-12-02", "Épicerie")
    dep.ajouter_depense(liste, 15.25, "Loisirs", "2026-11-20", "Cinéma")
    dep.ajouter_depense(liste, 30.00, "Alimentation", "2026-12-05", "Restaurant")
    return liste


def test_ajout():
    print("\n=== Test 1 : ajout de dépenses et numérotation automatique ===")
    liste = liste_exemple()
    assert len(liste) == 4
    assert liste[0] == {"numero": 1, "montant": 45.50, "categorie": "Transport",
                        "date": "2026-12-01", "description": "Essence"}
    assert liste[3]["numero"] == 4
    dep.afficher_depenses(liste)
    print("-> Réussi")


def test_ajout_par_saisie():
    print("\n=== Test 2 : ajout au clavier avec des saisies invalides ===")
    liste = []
    simuler_saisies(["abc", "-10", "0", "12,75", "", "transport",
                     "2026-13-01", "01-12-2026", "2026-12-03", "Autobus"])
    dep.saisir_depense(liste)
    assert liste[0]["montant"] == 12.75
    assert liste[0]["categorie"] == "Transport"
    assert liste[0]["date"] == "2026-12-03"
    print("-> Réussi")


def test_recherche():
    print("\n=== Test 3 : recherche d'une dépense par numéro ===")
    liste = liste_exemple()
    assert dep.rechercher_depense(liste, 1) == 0
    assert dep.rechercher_depense(liste, 3) == 2
    assert dep.rechercher_depense(liste, 99) == -1
    assert dep.rechercher_depense([], 1) == -1
    print("-> Réussi")


def test_suppression():
    print("\n=== Test 4 : suppression (existante, inexistante) ===")
    liste = liste_exemple()
    assert dep.supprimer_depense(liste, 2) is True
    assert len(liste) == 3
    assert dep.rechercher_depense(liste, 2) == -1
    assert dep.supprimer_depense(liste, 2) is False
    # Après une suppression, les numéros ne sont pas réutilisés
    nouvelle = dep.ajouter_depense(liste, 10.0, "Divers", "2026-12-06", "Test")
    assert nouvelle["numero"] == 5
    print("-> Réussi")


def test_suppression_par_saisie():
    print("\n=== Test 5 : suppression au clavier (annulée puis confirmée) ===")
    liste = liste_exemple()
    simuler_saisies(["1", "n"])
    dep.saisir_suppression(liste)
    assert len(liste) == 4
    simuler_saisies(["x", "1", "o"])
    dep.saisir_suppression(liste)
    assert len(liste) == 3
    simuler_saisies(["42"])
    dep.saisir_suppression(liste)
    assert len(liste) == 3
    print("-> Réussi")


def test_modification():
    print("\n=== Test 6 : modification (complète, partielle, inexistante) ===")
    liste = liste_exemple()
    assert dep.modifier_depense(liste, 1, 50.0, "Voiture", "2026-12-04", "Plein") is True
    assert liste[0] == {"numero": 1, "montant": 50.0, "categorie": "Voiture",
                        "date": "2026-12-04", "description": "Plein"}
    assert dep.modifier_depense(liste, 2, 99.99, None, None, None) is True
    assert liste[1]["montant"] == 99.99
    assert liste[1]["categorie"] == "Alimentation"
    assert dep.modifier_depense(liste, 99, 1.0, None, None, None) is False
    print("-> Réussi")


def test_modification_par_saisie():
    print("\n=== Test 7 : modification au clavier ===")
    liste = liste_exemple()
    simuler_saisies(["3", "-1", "18", "", "2026-02-30", "2026-11-21", ""])
    dep.saisir_modification(liste)
    assert liste[2] == {"numero": 3, "montant": 18.0, "categorie": "Loisirs",
                        "date": "2026-11-21", "description": "Cinéma"}
    print("-> Réussi")


def test_filtres():
    print("\n=== Test 8 : filtres par période, catégorie et montant ===")
    liste = liste_exemple()
    decembre = dep.filtrer_par_periode(liste, "2026-12-01", "2026-12-31")
    assert len(decembre) == 3
    assert len(dep.filtrer_par_periode(liste, "2025-01-01", "2025-12-31")) == 0
    assert len(dep.filtrer_par_periode(liste, "2026-12-02", "2026-12-02")) == 1
    alimentation = dep.filtrer_par_categorie(liste, "alimentation")
    assert len(alimentation) == 2
    assert len(dep.filtrer_par_categorie(liste, "Santé")) == 0
    assert len(dep.filtrer_par_montant(liste, 20, 50)) == 2
    assert len(dep.filtrer_par_montant(liste, 45.50, 45.50)) == 1
    dep.afficher_depenses(alimentation)
    print("-> Réussi")


def test_statistiques():
    print("\n=== Test 9 : statistiques ===")
    liste = liste_exemple()
    assert dep.montant_total(liste) == 210.75
    assert dep.depense_moyenne(liste) == 52.69
    assert dep.depense_plus_elevee(liste)["numero"] == 2
    assert dep.total_par_categorie(liste) == {"Transport": 45.5, "Alimentation": 150.0,
                                              "Loisirs": 15.25}
    dep.afficher_statistiques(liste)
    print("-> Réussi")


def test_statistiques_liste_vide():
    print("\n=== Test 10 : statistiques sur une liste vide ===")
    assert dep.montant_total([]) == 0
    assert dep.depense_moyenne([]) == 0
    assert dep.depense_plus_elevee([]) is None
    assert dep.total_par_categorie([]) == {}
    dep.afficher_statistiques([])
    dep.afficher_depenses([])
    print("-> Réussi")


input_original = builtins.input
test_ajout()
test_ajout_par_saisie()
test_recherche()
test_suppression()
test_suppression_par_saisie()
test_modification()
test_modification_par_saisie()
test_filtres()
test_statistiques()
test_statistiques_liste_vide()
builtins.input = input_original
print("\nTous les tests du module depenses sont réussis.")
