# 1.7 Gestion des erreurs

```{admonition} Objectifs de cette leçon
:class: tip
À la fin de cette leçon, tu sauras :
- Distinguer les types d'erreurs Python (SyntaxError, RuntimeError, LogicError)
- Intercepter les exceptions avec `try / except`
- Utiliser `finally` pour le nettoyage
- Lever une exception avec `raise`
- Créer tes propres exceptions personnalisées
```

---

## 1.7.1 Les types d'erreurs Python

Il existe trois grandes catégories d'erreurs en programmation :

### 1. Erreurs de syntaxe (`SyntaxError`)

Détectées **avant** l'exécution — Python ne peut pas comprendre ton code.

```python
# ❌ SyntaxError — Python refuse d'exécuter
# print("Bonjour"    ← parenthèse non fermée
# if x > 0          ← deux points manquants
#     print(x)
# for i in range(5) ← deux points manquants
```

```{admonition} Comment corriger une SyntaxError ?
:class: tip
VS Code souligne l'erreur en rouge. La ligne d'erreur affichée dans le terminal est souvent **la ligne suivante** de l'erreur réelle — remonte d'une ligne pour trouver le vrai problème.
```

### 2. Erreurs d'exécution (`RuntimeError` / Exceptions)

Détectées **pendant** l'exécution — Python commence, puis rencontre un problème.

```python
# ZeroDivisionError
result = 10 / 0

# TypeError — opération sur un mauvais type
age = "vingt" + 1

# ValueError — valeur impossible à convertir
nombre = int("abc")

# NameError — variable non définie
print(variable_inexistante)

# IndexError — index hors des limites
liste = [1, 2, 3]
print(liste[10])

# KeyError — clé inexistante dans un dict
d = {"nom": "Amadou"}
print(d["age"])

# FileNotFoundError — fichier introuvable
open("fichier_qui_nexiste_pas.txt")
```

### 3. Erreurs logiques

Le code s'exécute sans erreur, mais le **résultat est faux**. C'est le plus difficile à détecter !

```python
# ❌ Erreur logique — la moyenne est fausse
notes = [14, 16, 18]
# On oublie de diviser par len(notes) !
moyenne = sum(notes)   # 48, pas 16.0
```

---

## 1.7.2 Le bloc `try / except`

`try/except` permet d'**intercepter** une exception et de gérer l'erreur proprement, sans que le programme ne plante.

```python
# Sans try/except — le programme s'arrête brutalement
# age = int(input("Ton âge : "))  # si l'utilisateur tape "abc" → crash !

# Avec try/except — on gère l'erreur
try:
    age_str = input("Ton âge : ")
    age = int(age_str)              # peut lever ValueError
    print(f"Tu as {age} ans.")
    print(f"Tu seras à la retraite dans {65 - age} ans.")
except ValueError:
    print(f"❌ '{age_str}' n'est pas un âge valide. Entrez un nombre entier.")
```

### Anatomie de `try/except`

```
try:
    ┌──────────────────────────────────┐
    │ Code qui pourrait lever          │
    │ une exception                    │
    └──────────────────────────────────┘
    ↓ si exception levée ↓
except TypeException:
    ┌──────────────────────────────────┐
    │ Code pour gérer l'erreur         │
    └──────────────────────────────────┘
```

```python
# Saisie sécurisée d'une note
def saisir_note(message):
    while True:
        try:
            note = float(input(message))
            if not (0 <= note <= 20):
                print("La note doit être entre 0 et 20. Recommencez.")
                continue
            return note
        except ValueError:
            print("Entrez un nombre valide (ex : 14.5)")

note = saisir_note("Note de mathématiques : ")
print(f"Note saisie : {note}/20")
```

---

## 1.7.3 Capturer plusieurs types d'exceptions

```python
def diviser_entiers(a, b):
    try:
        resultat = a / b
        return int(resultat)
    except ZeroDivisionError:
        print("❌ Division par zéro impossible")
        return None
    except TypeError:
        print("❌ Les deux valeurs doivent être des nombres")
        return None

# Plusieurs exceptions dans un seul except
def calculer(a, b):
    try:
        return int(a) / int(b)
    except (ValueError, ZeroDivisionError) as e:
        print(f"❌ Erreur de calcul : {e}")
        return None

# Récupérer le message d'erreur avec 'as e'
try:
    note = int("abc")
except ValueError as e:
    print(f"Erreur : {e}")
    # Erreur : invalid literal for int() with base 10: 'abc'

# Capturer n'importe quelle exception (à éviter en production)
try:
    # ... du code risqué ...
    x = 1 / 0
except Exception as e:
    print(f"Une erreur inattendue s'est produite : {type(e).__name__}: {e}")
```

### Hiérarchie des exceptions communes

```
Exception
├── ValueError       → int("abc"), float("xyz")
├── TypeError        → "2" + 2, len(42)
├── ZeroDivisionError → 10 / 0
├── IndexError       → [1,2,3][10]
├── KeyError         → dict["cle_inexistante"]
├── NameError        → variable_non_definie
├── FileNotFoundError → open("inexistant.txt")
├── AttributeError   → "texte".nexiste_pas()
└── OverflowError    → très grand calcul
```

---

## 1.7.4 Le bloc `finally`

Le bloc `finally` s'exécute **toujours**, qu'une exception ait été levée ou non. Parfait pour le nettoyage des ressources.

```python
def lire_fichier(nom_fichier):
    fichier = None
    try:
        fichier = open(nom_fichier, "r", encoding="utf-8")
        contenu = fichier.read()
        return contenu
    except FileNotFoundError:
        print(f"❌ Le fichier '{nom_fichier}' n'existe pas")
        return None
    except PermissionError:
        print(f"❌ Permission refusée pour '{nom_fichier}'")
        return None
    finally:
        # S'exécute TOUJOURS — fichier ouvert ou non
        if fichier:
            fichier.close()
            print(f"✅ Fichier '{nom_fichier}' fermé")
```

### Structure complète `try / except / else / finally`

```python
try:
    # code qui pourrait lever une exception
    note = float(input("Note : "))
except ValueError:
    # exécuté si ValueError levée
    print("❌ Entrée invalide")
else:
    # exécuté si AUCUNE exception (tout s'est bien passé)
    print(f"✅ Note enregistrée : {note}")
finally:
    # exécuté dans TOUS les cas
    print("--- Fin de la saisie ---")
```

---

## 1.7.5 Lever une exception avec `raise`

`raise` te permet de déclencher une exception manuellement — utile pour valider des données.

```python
def valider_note(note):
    """Vérifie qu'une note est dans l'intervalle [0, 20]."""
    if not isinstance(note, (int, float)):
        raise TypeError(f"La note doit être un nombre, pas {type(note).__name__}")
    if note < 0 or note > 20:
        raise ValueError(f"La note {note} est hors de l'intervalle [0, 20]")
    return note

# Utilisation
try:
    valider_note(25)
except ValueError as e:
    print(f"Erreur : {e}")   # Erreur : La note 25 est hors de l'intervalle [0, 20]

try:
    valider_note("quinze")
except TypeError as e:
    print(f"Erreur : {e}")   # Erreur : La note doit être un nombre, pas str

# Propager une exception avec raise seul (dans un except)
def traiter_note(note):
    try:
        note_validee = valider_note(note)
        return note_validee * 5   # convertir sur 100
    except (ValueError, TypeError):
        print("Erreur rencontrée, propagation...")
        raise   # re-lève la même exception pour l'appelant
```

---

## 1.7.6 Créer ses propres exceptions

```python
# Définir des exceptions personnalisées (voir leçon POO pour les détails)
class ErreurCESAG(Exception):
    """Classe de base pour les erreurs CESAG."""
    pass

class NoteInvalideError(ErreurCESAG):
    """Levée quand une note est hors de l'intervalle [0, 20]."""
    def __init__(self, note, message=None):
        self.note = note
        self.message = message or f"Note {note} invalide (doit être entre 0 et 20)"
        super().__init__(self.message)

class EtudiantInconnuError(ErreurCESAG):
    """Levée quand un étudiant n'est pas trouvé."""
    def __init__(self, matricule):
        self.matricule = matricule
        super().__init__(f"Étudiant avec le matricule {matricule} non trouvé")

# Utilisation
def enregistrer_note(matricule, note):
    if note < 0 or note > 20:
        raise NoteInvalideError(note)
    
    etudiants_connus = {"CES001", "CES002", "CES003"}
    if matricule not in etudiants_connus:
        raise EtudiantInconnuError(matricule)
    
    print(f"✅ Note {note}/20 enregistrée pour l'étudiant {matricule}")

# Tester
try:
    enregistrer_note("CES999", 15)
except EtudiantInconnuError as e:
    print(f"❌ {e}")

try:
    enregistrer_note("CES001", 25)
except NoteInvalideError as e:
    print(f"❌ {e}")

try:
    enregistrer_note("CES001", 16)
except ErreurCESAG as e:   # capture toutes les erreurs CESAG
    print(f"❌ Erreur générale : {e}")
```

---

## Résumé de la leçon

```{admonition} Ce qu'il faut retenir
:class: tip

```python
# Structure complète
try:
    # code risqué
except TypeErreur1:
    # gérer erreur 1
except (TypeErreur2, TypeErreur3) as e:
    # gérer erreurs 2 et 3
else:
    # si aucune erreur
finally:
    # toujours exécuté (nettoyage)

# Lever une exception
raise ValueError("Message d'erreur")
raise   # re-lève l'exception courante (dans un except)

# Exceptions courantes
# ValueError       : valeur incorrecte  ex: int("abc")
# TypeError        : mauvais type       ex: len(42)
# ZeroDivisionError: division par zéro  ex: 10 / 0
# IndexError       : index hors limites ex: [1,2,3][10]
# KeyError         : clé dict absente   ex: d["inexistant"]
# FileNotFoundError: fichier manquant   ex: open("x.txt")
```
```

---

## TP 7 — Saisie sécurisée et validation

```{admonition} Exercice à faire en TD (45 minutes)
:class: warning

### Objectif
Créer un programme robuste qui ne plante jamais, quelle que soit la saisie.

### Consignes

Crée `saisie_securisee.py` avec les fonctions suivantes :

**1. Fonctions de saisie sécurisée (8 pts)**
```python
def saisir_entier(message, min_val=None, max_val=None):
    """
    Demande un entier à l'utilisateur en boucle jusqu'à obtenir une valeur valide.
    min_val et max_val sont optionnels (bornes incluses).
    """
    pass

def saisir_float(message, min_val=None, max_val=None):
    """Idem pour les flottants."""
    pass

def saisir_choix(message, choix_valides):
    """
    Demande à l'utilisateur de choisir parmi une liste de valeurs.
    Répète jusqu'à obtenir un choix valide.
    """
    pass

def saisir_oui_non(message):
    """Retourne True pour 'oui', False pour 'non'."""
    pass
```

**2. Système de notes avec validation (7 pts)**
Crée un programme qui :
- Demande le nombre de matières (entre 1 et 10)
- Pour chaque matière : demande le nom et la note (0-20)
- Calcule et affiche la moyenne
- Gère toutes les erreurs possibles (ValueError, ZeroDivisionError…)

**3. Gestion des erreurs de fichier (5 pts)**
- Essaie d'ouvrir un fichier `notes.txt`
- Si le fichier n'existe pas : le crée et y écrit les données saisies
- Si le fichier existe : y ajoute les nouvelles données
- Affiche un message approprié dans les deux cas

### Bonus
Créer une exception personnalisée `NoteInvalideError` avec un message détaillé.
```
