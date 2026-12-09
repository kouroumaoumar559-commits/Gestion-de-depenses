# Gestion des dépenses personnelles

Application console en Python (cours BIN1000 - Principes de programmation)
permettant à un utilisateur de gérer ses dépenses personnelles : ajout,
modification, suppression, recherche, filtres et statistiques, avec
sauvegarde des données dans un fichier JSON entre les exécutions.

## Lancer l'application

Python 3 est requis (aucune bibliothèque externe).

```
python main.py
```

Au premier lancement, le programme demande de créer le profil utilisateur.
Les données sont ensuite rechargées automatiquement à chaque démarrage.

## Structure du projet

| Fichier | Rôle |
|---|---|
| `main.py` | Programme principal : menu interactif, chargement et sauvegarde |
| `utilisateur.py` | Étape 1 : saisie, affichage et modification du profil (dictionnaire) |
| `depenses.py` | Étape 2 : ajout, modification, suppression, affichage, recherche, filtres et statistiques (liste de dictionnaires) |
| `persistance.py` | Étape 4 : sauvegarde et lecture du profil et des dépenses en JSON |
| `test_utilisateur.py` | Scénarios de tests du module utilisateur |
| `test_depenses.py` | Scénarios de tests du module depenses |
| `test_persistance.py` | Scénarios de tests du module persistance |
| `donnees_exemple.json` | Exemple de fichier de données |

Le fichier `donnees.json` est créé automatiquement dans le dossier du projet
lors de la première sauvegarde (option 9 ou en quittant avec l'option 0).

## Menu principal

```
===== Gestion des dépenses personnelles =====
1. Gérer le profil utilisateur
2. Ajouter une dépense
3. Modifier une dépense
4. Supprimer une dépense
5. Afficher toutes les dépenses
6. Rechercher une dépense
7. Filtrer les dépenses
8. Afficher les statistiques
9. Sauvegarder les données
0. Quitter
Votre choix :
```

## Exécuter les tests

```
python test_utilisateur.py
python test_depenses.py
python test_persistance.py
```

Chaque fichier affiche les scénarios exécutés et se termine par
« Tous les tests ... sont réussis. » Les saisies au clavier sont simulées
en remplaçant temporairement la fonction `input()`.

### Scénarios testés

**Utilisateur** : saisie normale ; saisie avec champ vide, âge invalide
(texte, négatif, plus de 120) et courriel invalide ; affichage d'un profil vide
et rempli ; modification partielle (Entrée garde la valeur) ; modification avec
valeurs invalides ; modification sans profil existant ; validation des courriels.

**Dépenses** : ajout et numérotation automatique ; ajout au clavier avec montant,
date et catégorie invalides ; recherche (trouvée, introuvable, liste vide) ;
suppression (existante, inexistante, numéros non réutilisés) ; suppression au
clavier annulée puis confirmée ; modification complète, partielle et inexistante ;
filtres par période, catégorie (sans tenir compte des majuscules) et montant ;
statistiques ; statistiques sur une liste vide.

**Persistance** : démarrage sans fichier ; sauvegarde et lecture du profil ;
sauvegarde et rechargement des dépenses (accents conservés) ; la sauvegarde des
dépenses ne supprime pas le profil ; simulation fermeture puis réouverture du
programme ; fichier JSON corrompu.

**Test manuel du menu** : choix invalides (`x`, `42`), ajout de 3 dépenses,
modification, suppression confirmée, suppression d'un numéro inexistant,
filtres, statistiques, sauvegarde, puis réouverture du programme pour vérifier
que le profil et les dépenses sont bien rechargés.
