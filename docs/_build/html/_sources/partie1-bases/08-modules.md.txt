# 1.8 Modules et bibliothèque standard

```{admonition} Objectifs de cette leçon
:class: tip
À la fin de cette leçon, tu sauras :
- Importer et utiliser les modules de la bibliothèque standard
- Utiliser `math`, `random`, `os`, `datetime` et `json`
- Créer tes propres modules et les importer
- Comprendre la portée des modules et l'espace de noms
```

---

## 1.8.1 Importer un module

Un **module** est un fichier Python contenant des fonctions, des classes et des variables réutilisables.

```python
# Importer tout le module
import math
print(math.pi)         # 3.141592653589793
print(math.sqrt(16))   # 4.0
print(math.floor(3.7)) # 3
print(math.ceil(3.2))  # 4

# Importer des éléments spécifiques
from math import sqrt, pi, floor
print(sqrt(25))   # 5.0  ← plus besoin d'écrire math.sqrt
print(pi)         # 3.141592653589793

# Importer avec un alias
import math as m
print(m.log(100, 10))  # 2.0  ← logarithme base 10

from math import factorial as fact
print(fact(6))   # 720

# Importer tout (⚠️ déconseillé en production)
from math import *   # importe sqrt, pi, sin, cos, etc.
print(sin(pi / 2))   # 1.0
```

---

## 1.8.2 Le module `math`

```python
import math

# Constantes
print(math.pi)     # 3.14159...
print(math.e)      # 2.71828... (nombre d'Euler)
print(math.inf)    # infini

# Fonctions de base
print(math.sqrt(144))     # 12.0  — racine carrée
print(math.pow(2, 10))    # 1024.0 — puissance (retourne float)
print(math.abs(-7))       # AttributeError → utiliser abs() built-in
print(abs(-7))             # 7

# Arrondi
print(math.floor(4.9))    # 4   — arrondi vers le bas
print(math.ceil(4.1))     # 5   — arrondi vers le haut
print(round(4.567, 2))    # 4.57 — arrondi standard

# Logarithmes et exponentielles
print(math.log(100, 10))  # 2.0  — log base 10
print(math.log(math.e))   # 1.0  — log naturel (base e)
print(math.exp(1))         # 2.718...

# Trigonométrie (en radians)
print(math.sin(math.pi / 2))    # 1.0
print(math.cos(0))               # 1.0
print(math.degrees(math.pi))     # 180.0 — radians → degrés
print(math.radians(90))          # 1.5707... — degrés → radians

# Application : calcul de l'hypoténuse
a, b = 3, 4
hypotenuse = math.sqrt(a**2 + b**2)
print(f"Hypoténuse : {hypotenuse}")  # 5.0
# Plus élégant :
print(math.hypot(a, b))  # 5.0
```

---

## 1.8.3 Le module `random`

```python
import random

# Nombre flottant aléatoire entre 0 et 1
print(random.random())            # ex: 0.7234...

# Entier aléatoire entre a et b (inclus)
note_aleatoire = random.randint(0, 20)
print(f"Note aléatoire : {note_aleatoire}")

# Flottant entre a et b
print(random.uniform(10.0, 20.0)) # ex: 14.73

# Choisir un élément aléatoire dans une liste
villes = ["Dakar", "Thiès", "Kaolack", "Saint-Louis", "Ziguinchor"]
ville_choisie = random.choice(villes)
print(f"Ville choisie : {ville_choisie}")

# Mélanger une liste (modification en place)
etudiants = ["Amadou", "Fatou", "Omar", "Aïssatou"]
random.shuffle(etudiants)
print(f"Ordre aléatoire : {etudiants}")

# Sélectionner n éléments aléatoires (sans répétition)
echantillon = random.sample(etudiants, 2)
print(f"2 étudiants sélectionnés : {echantillon}")

# Fixer la graine (pour des résultats reproductibles — utile en tests)
random.seed(42)
print(random.randint(0, 100))   # toujours 63 avec seed=42

# Application : générer des notes de test
def generer_notes(n, min_note=8, max_note=20):
    """Génère n notes aléatoires réalistes."""
    return [round(random.uniform(min_note, max_note), 1) for _ in range(n)]

notes_fictives = generer_notes(20)
print(f"Notes générées : {notes_fictives}")
print(f"Moyenne : {sum(notes_fictives)/len(notes_fictives):.2f}")
```

---

## 1.8.4 Le module `os`

```python
import os

# Répertoire courant
print(os.getcwd())   # /home/amadou/cours-python

# Lister les fichiers d'un dossier
fichiers = os.listdir(".")   # "." = dossier courant
print(fichiers)

# Vérifier si un fichier / dossier existe
print(os.path.exists("notes.txt"))      # True ou False
print(os.path.isfile("notes.txt"))      # True si c'est un fichier
print(os.path.isdir("cours-python"))    # True si c'est un dossier

# Créer un dossier
if not os.path.exists("resultats"):
    os.makedirs("resultats")   # crée le dossier (et les parents)
    print("Dossier 'resultats' créé")

# Manipuler les chemins (portable Windows/macOS/Linux)
dossier = "cours-python"
fichier = "notes.txt"
chemin_complet = os.path.join(dossier, fichier)
print(chemin_complet)   # cours-python/notes.txt  (ou cours-python\notes.txt sur Windows)

# Séparateur de chemin
print(os.sep)      # / sur Linux/Mac, \ sur Windows

# Variables d'environnement
utilisateur = os.environ.get("USER", "inconnu")
print(f"Utilisateur : {utilisateur}")

# Nom du fichier sans le chemin
print(os.path.basename("/home/amadou/notes.txt"))   # notes.txt
print(os.path.dirname("/home/amadou/notes.txt"))    # /home/amadou
print(os.path.splitext("notes.txt"))                 # ('notes', '.txt')
```

---

## 1.8.5 Le module `datetime`

```python
from datetime import datetime, date, timedelta

# Date et heure actuelles
maintenant = datetime.now()
print(maintenant)                # 2025-09-15 14:32:45.123456
print(maintenant.year)           # 2025
print(maintenant.month)          # 9
print(maintenant.day)            # 15
print(maintenant.hour)           # 14

# Créer une date spécifique
rentree = date(2025, 10, 1)
print(rentree)                   # 2025-10-01
print(rentree.strftime("%d/%m/%Y"))  # 01/10/2025

# Formater une date
print(maintenant.strftime("%A %d %B %Y à %H:%M"))  # Monday 15 September 2025 à 14:32

# Calculer une différence de dates
exam_final = date(2026, 1, 15)
aujourd_hui = date.today()
jours_restants = (exam_final - aujourd_hui).days
print(f"Jours avant l'examen final : {jours_restants} jours")

# Ajouter / soustraire des durées
dans_30_jours = aujourd_hui + timedelta(days=30)
il_y_a_1_semaine = aujourd_hui - timedelta(weeks=1)
print(f"Dans 30 jours : {dans_30_jours}")
print(f"Il y a 1 semaine : {il_y_a_1_semaine}")

# Application : calculer l'âge
def calculer_age(date_naissance_str):
    """Calcule l'âge à partir d'une date au format 'YYYY-MM-DD'."""
    naissance = datetime.strptime(date_naissance_str, "%Y-%m-%d").date()
    aujourd_hui = date.today()
    age = aujourd_hui.year - naissance.year
    # Ajuster si l'anniversaire n'est pas encore passé
    if (aujourd_hui.month, aujourd_hui.day) < (naissance.month, naissance.day):
        age -= 1
    return age

print(calculer_age("2004-05-20"))   # âge calculé dynamiquement
```

---

## 1.8.6 Le module `json`

JSON (JavaScript Object Notation) est le format standard d'échange de données sur le Web.

```python
import json

# Python → JSON (sérialisation)
etudiant = {
    "prenom": "Amadou",
    "nom": "Diallo",
    "age": 21,
    "notes": [14.5, 16.0, 18.0],
    "actif": True
}

# Convertir en chaîne JSON
json_str = json.dumps(etudiant)
print(json_str)
# {"prenom": "Amadou", "nom": "Diallo", "age": 21, "notes": [14.5, 16.0, 18.0], "actif": true}

# Avec indentation pour la lisibilité
json_joli = json.dumps(etudiant, indent=2, ensure_ascii=False)
print(json_joli)

# JSON → Python (désérialisation)
json_texte = '{"prenom": "Fatou", "note": 18.0, "admis": true}'
donnees = json.loads(json_texte)
print(donnees["prenom"])   # Fatou
print(type(donnees))       # <class 'dict'>

# Écrire dans un fichier JSON
with open("etudiants.json", "w", encoding="utf-8") as f:
    json.dump(etudiant, f, indent=2, ensure_ascii=False)
print("✅ Fichier JSON créé")

# Lire depuis un fichier JSON
with open("etudiants.json", "r", encoding="utf-8") as f:
    donnees_lues = json.load(f)
print(f"Lu : {donnees_lues['prenom']} {donnees_lues['nom']}")
```

---

## 1.8.7 Créer ses propres modules

Tout fichier Python est un module importable !

```python
# Fichier : cesag_utils.py
"""Module utilitaire pour la gestion académique CESAG."""

ETABLISSEMENT = "CESAG"
ANNEE_ACADEMIQUE = "2025-2026"
FILIERE_L1 = ["MIAGE", "TBFA", "MBA", "DTS"]

def calculer_mention(note):
    """Retourne la mention pour une note/20."""
    if note >= 18: return "Très Honorable"
    elif note >= 16: return "Honorable"
    elif note >= 14: return "Bien"
    elif note >= 12: return "Assez Bien"
    elif note >= 10: return "Passable"
    else: return "Insuffisant"

def formater_note(note):
    """Retourne une note formatée avec sa mention."""
    mention = calculer_mention(note)
    return f"{note:.2f}/20 — {mention}"

def calculer_moyenne(notes):
    """Calcule la moyenne d'une liste de notes."""
    if not notes:
        return 0.0
    return sum(notes) / len(notes)
```

```python
# Fichier : main.py (dans le MÊME dossier que cesag_utils.py)
import cesag_utils

print(cesag_utils.ETABLISSEMENT)   # CESAG
print(cesag_utils.calculer_mention(16.5))   # Honorable

# Ou import sélectif
from cesag_utils import calculer_moyenne, formater_note

notes = [14.5, 16.0, 18.0, 12.5]
moy = calculer_moyenne(notes)
print(formater_note(moy))   # 15.25/20 — Bien
```

### La variable `__name__`

```python
# Dans cesag_utils.py :

def calculer_mention(note):
    # ...
    pass

# Ce bloc ne s'exécute QUE si on lance directement ce fichier
# Il ne s'exécute PAS si le module est importé
if __name__ == "__main__":
    # Tests du module
    print("Test de calculer_mention :")
    print(calculer_mention(16))    # Honorable
    print(calculer_mention(8))     # Insuffisant
    print("Tests passés ✅")
```

---

## Résumé de la leçon

```{admonition} Ce qu'il faut retenir
:class: tip

```python
# Importer
import module                    # accès avec module.fonction()
from module import fonction      # accès direct
import module as alias           # accès avec alias.fonction()

# Modules standards essentiels
import math      # sqrt, pi, floor, ceil, log, sin...
import random    # randint, choice, shuffle, sample, seed
import os        # getcwd, listdir, path.exists, makedirs, path.join
import datetime  # datetime, date, timedelta
import json      # dumps, loads, dump, load

# Créer son propre module
# → écrire un fichier .py dans le même dossier
# → importer comme n'importe quel module

# if __name__ == "__main__": → code de test isolé
```
```

---

## TP 8 — Gestionnaire de données JSON

```{admonition} Exercice à faire en TD (45 minutes)
:class: warning

### Objectif
Créer un gestionnaire de promotions CESAG avec persistance des données en JSON.

### Consignes

Crée `gestionnaire_cesag.py` qui :

**1. Structure de données (4 pts)**
Le fichier JSON a cette structure :
```json
{
  "promotion": "L1 MIAGE 2025-2026",
  "etudiants": [
    {
      "matricule": "CES001",
      "prenom": "Amadou",
      "nom": "Diallo",
      "notes": {"maths": 16, "info": 18, "gestion": 14, "anglais": 12}
    }
  ]
}
```

**2. Fonctions de gestion (8 pts)**
```python
def charger_donnees(fichier):
    """Charge le fichier JSON ou retourne une structure vide."""

def sauvegarder_donnees(fichier, donnees):
    """Sauvegarde les données dans le fichier JSON."""

def ajouter_etudiant(donnees, matricule, prenom, nom):
    """Ajoute un étudiant si le matricule n'existe pas déjà."""

def ajouter_note(donnees, matricule, matiere, note):
    """Ajoute ou met à jour une note pour un étudiant."""

def afficher_bilan(donnees):
    """Affiche le bilan de toute la promotion avec stats."""
```

**3. Menu interactif (8 pts)**
Crée un menu avec les options :
1. Afficher tous les étudiants
2. Ajouter un étudiant
3. Saisir des notes
4. Afficher le bilan complet
5. Exporter un rapport (fichier texte avec la date du jour)
0. Quitter (les données sont automatiquement sauvegardées)

### Bonus
Utiliser `datetime` pour horodater chaque ajout et afficher les étudiants inscrits depuis moins de 30 jours avec un badge "Nouveau".
```
