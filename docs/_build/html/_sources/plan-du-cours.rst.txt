.. _plan-du-cours:

=========================
Plan détaillé du cours
=========================

Structure complète des **12 leçons** en deux parties — 30 heures, 6 séances de 5h.

.. list-table::
   :widths: 15 85
   :header-rows: 0

   * - **Partie 1**
     - Les bases de Python — 8 leçons — Séances 1 à 4
   * - **Partie 2**
     - Programmation Orientée Objet — 4 leçons — Séances 5 et 6

----

Partie 1 — Les bases de Python
================================

1.1 Environnement de travail
------------------------------

.. hlist::
   :columns: 1

   * 1.1.1 Installer Python 3 et vérifier l'installation
   * 1.1.2 Découvrir VS Code — interface, extensions, raccourcis
   * 1.1.3 Le terminal / invite de commande — navigation, commandes de base
   * 1.1.4 Créer et exécuter un premier script Python
   * 1.1.5 L'interpréteur interactif Python (REPL)
   * *TP 1 — Mon premier programme : « Bonjour CESAG ! »*

----

1.2 Variables et types de données
------------------------------------

.. hlist::
   :columns: 1

   * 1.2.1 Qu'est-ce qu'une variable ?
   * 1.2.2 Les types de base : ``int``, ``float``, ``str``, ``bool``, ``None``
   * 1.2.3 Règles de nommage et conventions (snake_case)
   * 1.2.4 Les opérateurs arithmétiques
   * 1.2.5 Les opérateurs de comparaison et logiques
   * 1.2.6 La fonction ``input()`` — lire une entrée utilisateur
   * 1.2.7 Conversions de types : ``int()``, ``float()``, ``str()``
   * 1.2.8 Les f-strings — affichage formaté
   * *TP 2 — Calculatrice de moyenne CESAG*

----

1.3 Structures de données
---------------------------

.. hlist::
   :columns: 1

   * 1.3.1 Les listes ``list`` — création, accès, modification
   * 1.3.2 Méthodes des listes : ``append``, ``insert``, ``remove``, ``sort``…
   * 1.3.3 Le slicing — extraire des sous-listes
   * 1.3.4 Les tuples ``tuple`` — immuables et ordonnés
   * 1.3.5 Les dictionnaires ``dict`` — paires clé/valeur
   * 1.3.6 Méthodes des dictionnaires : ``keys()``, ``values()``, ``items()``
   * 1.3.7 Les ensembles ``set`` — unicité et opérations ensemblistes
   * 1.3.8 Quand utiliser quelle structure ?
   * *TP 3 — Annuaire étudiant CESAG*

----

1.4 Structures conditionnelles
---------------------------------

.. hlist::
   :columns: 1

   * 1.4.1 L'instruction ``if``
   * 1.4.2 ``if / else``
   * 1.4.3 ``if / elif / else`` — conditions multiples
   * 1.4.4 Les opérateurs ``in`` et ``not in``
   * 1.4.5 L'expression conditionnelle ternaire
   * 1.4.6 Imbrication de conditions
   * *TP 4 — Système de notes et mentions*

----

1.5 Boucles et itérations
---------------------------

.. hlist::
   :columns: 1

   * 1.5.1 La boucle ``for`` — itération sur une séquence
   * 1.5.2 La fonction ``range()``
   * 1.5.3 La boucle ``while``
   * 1.5.4 ``break`` et ``continue``
   * 1.5.5 ``else`` sur une boucle
   * 1.5.6 Boucles imbriquées
   * 1.5.7 Les compréhensions de liste
   * *TP 5 — Jeu du plus ou moins*

----

1.6 Fonctions
---------------

.. hlist::
   :columns: 1

   * 1.6.1 Définir une fonction avec ``def``
   * 1.6.2 Paramètres et arguments
   * 1.6.3 La valeur de retour ``return``
   * 1.6.4 Paramètres par défaut et arguments nommés
   * 1.6.5 Portée des variables : locale vs globale
   * 1.6.6 Les docstrings — documenter ses fonctions
   * 1.6.7 Fonctions récursives
   * 1.6.8 Fonctions lambda
   * *TP 6 — Bibliothèque de fonctions mathématiques*

----

1.7 Gestion des erreurs
-------------------------

.. hlist::
   :columns: 1

   * 1.7.1 Les types d'erreurs Python : SyntaxError, TypeError, ValueError…
   * 1.7.2 Le bloc ``try / except``
   * 1.7.3 Capturer plusieurs types d'exceptions
   * 1.7.4 Le bloc ``finally``
   * 1.7.5 Lever une exception avec ``raise``
   * 1.7.6 Créer ses propres exceptions
   * *TP 7 — Saisie sécurisée et validation*

----

1.8 Modules et bibliothèque standard
---------------------------------------

.. hlist::
   :columns: 1

   * 1.8.1 Importer un module : ``import``, ``from … import``
   * 1.8.2 Le module ``math`` — fonctions mathématiques
   * 1.8.3 Le module ``random`` — nombres aléatoires
   * 1.8.4 Le module ``os`` — interaction avec le système
   * 1.8.5 Le module ``datetime`` — dates et heures
   * 1.8.6 Le module ``json`` — sérialisation de données
   * 1.8.7 Créer ses propres modules
   * *TP 8 — Gestionnaire de données JSON*

----

Partie 2 — Programmation Orientée Objet
==========================================

2.1 Environnements virtuels et pip
-------------------------------------

.. hlist::
   :columns: 1

   * 2.1.1 Pourquoi les environnements virtuels ?
   * 2.1.2 Créer un environnement virtuel avec ``venv``
   * 2.1.3 Activer et désactiver l'environnement
   * 2.1.4 Installer des paquets avec ``pip``
   * 2.1.5 Sauvegarder les dépendances : ``requirements.txt``
   * 2.1.6 VS Code et les environnements virtuels

----

2.2 Classes et objets
-----------------------

.. hlist::
   :columns: 1

   * 2.2.1 Paradigme orienté objet — concepts fondamentaux
   * 2.2.2 Définir une classe avec ``class``
   * 2.2.3 Le constructeur ``__init__`` et ``self``
   * 2.2.4 Attributs d'instance et attributs de classe
   * 2.2.5 Méthodes d'instance
   * 2.2.6 Méthodes spéciales : ``__str__``, ``__repr__``, ``__len__``
   * 2.2.7 Encapsulation — attributs privés et propriétés
   * *TP 9 — Système de gestion des étudiants CESAG*

----

2.3 Héritage et polymorphisme
--------------------------------

.. hlist::
   :columns: 1

   * 2.3.1 Le principe d'héritage
   * 2.3.2 Syntaxe de l'héritage en Python
   * 2.3.3 Redéfinir (overrider) une méthode
   * 2.3.4 La fonction ``super()``
   * 2.3.5 Héritage multiple
   * 2.3.6 Polymorphisme — même interface, comportements différents
   * 2.3.7 Les fonctions ``isinstance()`` et ``issubclass()``
   * 2.3.8 Classes abstraites avec ``abc``
   * *TP 10 — Hiérarchie de personnels CESAG*

----

2.4 Bibliothèques tierces — pandas
--------------------------------------

.. hlist::
   :columns: 1

   * 2.4.1 Installer pandas dans l'environnement virtuel
   * 2.4.2 Le ``DataFrame`` — la structure centrale de pandas
   * 2.4.3 Créer un DataFrame depuis un dictionnaire ou un fichier CSV
   * 2.4.4 Explorer les données : ``head()``, ``info()``, ``describe()``
   * 2.4.5 Sélection de colonnes et de lignes
   * 2.4.6 Filtrer les données avec des conditions booléennes
   * 2.4.7 Trier, grouper et agréger
   * 2.4.8 Exporter vers CSV et Excel
   * *TP Final — Analyse des résultats des étudiants CESAG*
