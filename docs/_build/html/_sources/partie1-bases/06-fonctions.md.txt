# 1.6 Fonctions

```{admonition} Objectifs de cette leçon
:class: tip
À la fin de cette leçon, tu sauras :
- Définir et appeler une fonction avec `def`
- Utiliser des paramètres, des valeurs par défaut et `return`
- Comprendre la portée des variables (locale vs globale)
- Documenter tes fonctions avec des docstrings
- Écrire des fonctions récursives simples
- Utiliser les fonctions lambda pour des cas simples
```

---

## 1.6.1 Définir une fonction avec `def`

Une fonction est un **bloc de code nommé et réutilisable**. Elle évite la répétition et rend le code plus lisible et maintenable.

```python
# Définition de la fonction
def saluer():
    print("Bonjour depuis une fonction !")
    print("Bienvenue au CESAG.")

# Appel de la fonction (on peut l'appeler autant de fois qu'on veut)
saluer()
saluer()
```

```{admonition} Pourquoi les fonctions ?
:class: note
Sans fonctions, si tu veux calculer une moyenne 10 fois dans ton programme, tu copierais 10 fois le même code. Avec une fonction, tu l'écris **une fois** et tu l'appelles 10 fois.

**DRY — Don't Repeat Yourself** : c'est le principe fondamental !
```

---

## 1.6.2 Paramètres et arguments

Les **paramètres** sont des variables locales à la fonction, définies dans sa signature.
Les **arguments** sont les valeurs passées lors de l'appel.

```python
# Fonction avec un paramètre
def saluer(prenom):
    print(f"Bonjour, {prenom} ! Bienvenue au CESAG.")

saluer("Amadou")   # argument = "Amadou"
saluer("Fatou")
saluer("Omar")

# Plusieurs paramètres
def afficher_etudiant(prenom, nom, filiere):
    print(f"Étudiant : {prenom.title()} {nom.upper()} — {filiere}")

afficher_etudiant("amadou", "diallo", "MIAGE")
afficher_etudiant("fatou", "sow", "TBFA")
```

### Arguments nommés (keyword arguments)

```python
def afficher_etudiant(prenom, nom, filiere):
    print(f"{prenom} {nom} — {filiere}")

# Appel avec arguments nommés → l'ordre n'a pas d'importance
afficher_etudiant(nom="Diallo", filiere="MIAGE", prenom="Amadou")
```

---

## 1.6.3 La valeur de retour `return`

`return` permet à une fonction de **renvoyer un résultat** utilisable dans le programme.

```python
# Fonction qui retourne une valeur
def calculer_moyenne(notes):
    total = sum(notes)
    moyenne = total / len(notes)
    return moyenne

# Utiliser la valeur retournée
notes_amadou = [14.5, 16.0, 12.5, 18.0, 11.0]
moy = calculer_moyenne(notes_amadou)
print(f"Moyenne : {moy:.2f}/20")

# La valeur retournée peut être utilisée directement
if calculer_moyenne(notes_amadou) >= 14:
    print("Mention Bien !")

# Une fonction sans return retourne None implicitement
def afficher_titre(titre):
    print(f"=== {titre} ===")

resultat = afficher_titre("Bulletin")  # affiche, mais retourne None
print(resultat)   # None
```

### Retourner plusieurs valeurs

```python
def analyser_notes(notes):
    """Calcule la moyenne, le min et le max d'une liste de notes."""
    moyenne = sum(notes) / len(notes)
    note_min = min(notes)
    note_max = max(notes)
    return moyenne, note_min, note_max   # retourne un tuple

notes = [14.5, 16.0, 12.5, 18.0, 11.0]

# Déstructuration du tuple retourné
moy, mini, maxi = analyser_notes(notes)
print(f"Moyenne : {moy:.2f} | Min : {mini} | Max : {maxi}")

# Ou sans déstructuration
resultats = analyser_notes(notes)
print(f"Tuple retourné : {resultats}")
print(f"Moyenne : {resultats[0]:.2f}")
```

### Quitter une fonction tôt

```python
def diviser(a, b):
    if b == 0:
        print("Erreur : division par zéro impossible !")
        return None   # sortie anticipée
    return a / b

print(diviser(10, 2))   # 5.0
print(diviser(10, 0))   # affiche erreur, retourne None
```

---

## 1.6.4 Paramètres par défaut

```python
def afficher_bulletin(prenom, nom, note, filiere="MIAGE", annee=2025):
    print(f"Bulletin {annee} — {prenom} {nom} [{filiere}] : {note}/20")

# Appel sans les paramètres avec valeur par défaut
afficher_bulletin("Amadou", "Diallo", 15.5)
# → Bulletin 2025 — Amadou Diallo [MIAGE] : 15.5/20

# Surcharger une valeur par défaut
afficher_bulletin("Fatou", "Sow", 17.0, filiere="MBA", annee=2026)
# → Bulletin 2026 — Fatou Sow [MBA] : 17.0/20
```

```{admonition} Règle importante
:class: warning
Les paramètres avec valeur par défaut doivent toujours venir **après** les paramètres obligatoires.

```python
# ✅ Correct
def f(a, b, c=10, d=20):
    pass

# ❌ Erreur de syntaxe
def f(a, b=10, c):   # SyntaxError !
    pass
```
```

### `*args` — nombre variable d'arguments positionnels

```python
def somme(*nombres):
    """Calcule la somme de n'importe quel nombre de valeurs."""
    total = 0
    for n in nombres:
        total += n
    return total

print(somme(1, 2))           # 3
print(somme(1, 2, 3, 4, 5))  # 15
print(somme(10, 20, 30))     # 60

def afficher_notes(etudiant, *notes):
    print(f"{etudiant} : ", end="")
    for note in notes:
        print(f"{note}", end=" ")
    print(f"→ moyenne : {sum(notes)/len(notes):.2f}")

afficher_notes("Amadou", 14, 16, 18, 12)
```

### `**kwargs` — nombre variable d'arguments nommés

```python
def creer_profil(**infos):
    print("Profil étudiant :")
    for cle, valeur in infos.items():
        print(f"  {cle}: {valeur}")

creer_profil(prenom="Fatou", nom="Diallo", age=20, filiere="MIAGE")
```

---

## 1.6.5 Portée des variables : locale vs globale

```python
# Variable globale — définie en dehors de toute fonction
etablissement = "CESAG"
annee = 2025

def afficher_info():
    # Variable locale — définie à l'intérieur de la fonction
    message = "Bienvenue"
    print(f"{message} au {etablissement} — {annee}")   # peut lire les globales

afficher_info()

# ❌ La variable locale n'existe pas en dehors de la fonction
# print(message)   # NameError: name 'message' is not defined

# Modifier une variable globale depuis une fonction
compteur = 0

def incrementer():
    global compteur   # déclarer qu'on veut modifier la variable globale
    compteur += 1

incrementer()
incrementer()
print(compteur)   # 2
```

```{admonition} Bonne pratique
:class: tip
Évite d'utiliser `global` autant que possible. Préfère **passer les valeurs en paramètre** et **retourner** le résultat. C'est plus propre et plus testable.

```python
# ❌ Mauvaise pratique
compteur = 0
def incrementer():
    global compteur
    compteur += 1

# ✅ Bonne pratique
def incrementer(compteur):
    return compteur + 1

compteur = 0
compteur = incrementer(compteur)
```
```

---

## 1.6.6 Les docstrings — documenter ses fonctions

Un **docstring** est une chaîne de documentation placée juste après `def`.

```python
def calculer_mention(note):
    """
    Retourne la mention correspondant à une note sur 20.
    
    Args:
        note (float): La note entre 0 et 20.
    
    Returns:
        str: La mention correspondante.
    
    Raises:
        ValueError: Si la note est hors de l'intervalle [0, 20].
    
    Examples:
        >>> calculer_mention(16)
        'Très Bien'
        >>> calculer_mention(9)
        'Insuffisant'
    """
    if not (0 <= note <= 20):
        raise ValueError(f"Note {note} hors de l'intervalle [0, 20]")
    
    if note >= 18:
        return "Très Honorable"
    elif note >= 16:
        return "Honorable"
    elif note >= 14:
        return "Bien"
    elif note >= 12:
        return "Assez Bien"
    elif note >= 10:
        return "Passable"
    else:
        return "Insuffisant"

# Accéder au docstring
help(calculer_mention)
print(calculer_mention.__doc__)
```

---

## 1.6.7 Fonctions récursives

Une fonction récursive s'**appelle elle-même**. Elle doit toujours avoir un **cas de base** pour éviter la récursion infinie.

```python
def factorielle(n):
    """Calcule n! de façon récursive.
    
    factorielle(0) = 1  ← cas de base
    factorielle(n) = n × factorielle(n-1)  ← cas récursif
    """
    if n == 0 or n == 1:   # cas de base
        return 1
    else:
        return n * factorielle(n - 1)   # appel récursif

print(factorielle(5))   # 120  (5 × 4 × 3 × 2 × 1)
print(factorielle(0))   # 1

# Visualiser les appels récursifs
def factorielle_verbose(n, profondeur=0):
    indent = "  " * profondeur
    print(f"{indent}factorielle({n}) appelée")
    if n <= 1:
        print(f"{indent}→ retourne 1")
        return 1
    resultat = n * factorielle_verbose(n - 1, profondeur + 1)
    print(f"{indent}→ retourne {n} × ... = {resultat}")
    return resultat

factorielle_verbose(4)
```

```{admonition} Récursion vs itération
:class: note
La récursion est élégante mais plus lente et limitée en profondeur (Python limite à ~1000 appels récursifs). Pour des calculs importants, préfère les boucles.
```

---

## 1.6.8 Fonctions lambda

Les fonctions lambda sont des **fonctions anonymes** sur une seule ligne.

```python
# Syntaxe : lambda paramètres: expression

# Équivalent de :
# def doubler(x):
#     return x * 2
doubler = lambda x: x * 2
print(doubler(5))   # 10

# Trier avec une clé personnalisée
etudiants = [
    {"prenom": "Omar", "note": 12.5},
    {"prenom": "Fatou", "note": 18.0},
    {"prenom": "Amadou", "note": 15.5},
]

# Trier par note décroissante
etudiants_tries = sorted(etudiants, key=lambda e: e["note"], reverse=True)
for e in etudiants_tries:
    print(f"{e['prenom']}: {e['note']}")

# Avec map() — appliquer une fonction à chaque élément
notes = [14.5, 16.0, 12.5, 18.0]
sur_100 = list(map(lambda n: n * 5, notes))
print(sur_100)  # [72.5, 80.0, 62.5, 90.0]

# Avec filter() — filtrer les éléments
notes_passage = list(filter(lambda n: n >= 10, notes))
print(notes_passage)  # [14.5, 16.0, 12.5, 18.0]
```

---

## Résumé de la leçon

```{admonition} Ce qu'il faut retenir
:class: tip

```python
# Définir une fonction
def nom_fonction(param1, param2, param3=valeur_defaut):
    """Docstring — description de la fonction."""
    # corps de la fonction
    return resultat

# Appeler une fonction
resultat = nom_fonction(arg1, arg2)
resultat = nom_fonction(arg1, param2=arg2)

# Arguments variables
def f(*args):    # tuple d'arguments positionnels
def f(**kwargs): # dict d'arguments nommés

# Lambda
f = lambda x, y: x + y

# Portée
variable_globale = 10         # accessible partout
def f():
    variable_locale = 20      # accessible seulement dans f()
    global variable_globale   # pour modifier la variable globale
```
```

---

## TP 6 — Bibliothèque de fonctions pour CESAG

```{admonition} Exercice à faire en TD (45 minutes)
:class: warning

### Objectif
Créer un module de fonctions réutilisables pour la gestion académique du CESAG.

### Consignes

Crée `fonctions_cesag.py` qui définit et utilise les fonctions suivantes :

**1. Fonctions de calcul (8 pts)**
```python
def calculer_moyenne_ponderee(notes, coefficients):
    """Calcule la moyenne pondérée. notes et coefficients sont des listes."""
    pass  # À implémenter

def calculer_mention(note):
    """Retourne la mention pour une note donnée."""
    pass

def est_admis(notes_matieres, coefficients):
    """
    Retourne True si l'étudiant est admis.
    Règles : moyenne >= 10 ET aucune note matière < 5.
    """
    pass

def top_etudiants(liste_etudiants, n=3):
    """Retourne les n meilleurs étudiants (dictionnaires {prenom, moyenne})."""
    pass
```

**2. Fonctions d'affichage (6 pts)**
```python
def afficher_ligne(largeur=50, caractere="="):
    """Affiche une ligne de séparation."""
    pass

def afficher_bulletin(prenom, nom, notes_dict):
    """
    Affiche un bulletin complet.
    notes_dict : {"Maths": (16, 4), "Info": (18, 4), ...}  ← (note, coef)
    """
    pass
```

**3. Programme principal (6 pts)**
- Crée une liste de 5 étudiants avec leurs notes
- Appelle toutes tes fonctions
- Affiche le bulletin de chaque étudiant
- Affiche le classement final (top 3)
- Affiche les statistiques (moyenne de la promo, % d'admis)

### Bonus
Ajouter une fonction `generer_rapport(etudiants)` qui écrit les résultats dans un fichier texte `rapport.txt`.
```
