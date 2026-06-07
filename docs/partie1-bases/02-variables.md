# 1.2 Variables et types de données

```{admonition} Objectifs de cette leçon
:class: tip
À la fin de cette leçon, tu sauras :
- Déclarer et utiliser des variables Python
- Distinguer les types : int, float, str, bool, None
- Utiliser les opérateurs arithmétiques, de comparaison et logiques
- Lire une entrée utilisateur avec `input()`
- Convertir les types et formater l'affichage avec les f-strings
```

---

## 1.2.1 Qu'est-ce qu'une variable ?

Une variable est une **case mémoire nommée** qui stocke une valeur. En Python, créer une variable est simple : il suffit de lui affecter une valeur.

```python
# Syntaxe : nom_variable = valeur
prenom = "Amadou"
age = 21
note_moyenne = 14.5
est_inscrit = True

print(prenom)       # Amadou
print(age)          # 21
print(note_moyenne) # 14.5
```

```{admonition} Python est à typage dynamique
:class: note
Contrairement à certains langages (Java, C++), tu n'as **pas besoin de déclarer le type** d'une variable. Python le déduit automatiquement de la valeur que tu lui affectes.
```

### Vérifier le type d'une variable

```python
prenom = "Fatou"
age = 20
note = 15.75
est_major = True

print(type(prenom))     # <class 'str'>
print(type(age))        # <class 'int'>
print(type(note))       # <class 'float'>
print(type(est_major))  # <class 'bool'>
```

### Réaffecter une variable

```python
score = 10
print(score)  # 10

score = 18    # La variable change de valeur
print(score)  # 18

score = score + 2   # On utilise l'ancienne valeur pour calculer la nouvelle
print(score)  # 20
```

---

## 1.2.2 Les types de données fondamentaux

### `int` — Entiers

```python
nombre_etudiants = 45
annee = 2025
temperature = -3
solde = 0

# Les entiers supportent toutes les opérations mathématiques
print(10 + 3)   # 13
print(10 - 3)   # 7
print(10 * 3)   # 30
print(10 // 3)  # 3  ← division entière (quotient)
print(10 % 3)   # 1  ← modulo (reste de la division)
print(2 ** 10)  # 1024 ← puissance
```

### `float` — Nombres décimaux

```python
note = 14.5
pi = 3.14159
taux_interet = 0.075

print(1 / 3)    # 0.3333333333333333
print(round(1/3, 2))  # 0.33  ← arrondir à 2 décimales
```

```{admonition} Attention aux flottants !
:class: warning
```python
print(0.1 + 0.2)  # 0.30000000000000004  ← pas 0.3 !
```
C'est une limitation de la représentation binaire des décimaux. Pour les calculs financiers, utilise le module `decimal`.
```

### `str` — Chaînes de caractères

```python
nom = "Diallo"
prenom = 'Aïssatou'   # guillemets simples ou doubles, au choix
message = """Bienvenue
au CESAG !"""          # Triple guillemets → texte multi-lignes

# Concaténation (coller des chaînes)
nom_complet = prenom + " " + nom
print(nom_complet)  # Aïssatou Diallo

# Répétition
print("-" * 30)     # ------------------------------

# Longueur
print(len("CESAG"))  # 5

# Accès à un caractère (index commence à 0 !)
mot = "Python"
print(mot[0])   # P
print(mot[1])   # y
print(mot[-1])  # n  ← le dernier
```

### Méthodes utiles des chaînes

```python
texte = "  Bonjour Dakar  "

print(texte.upper())      # "  BONJOUR DAKAR  "
print(texte.lower())      # "  bonjour dakar  "
print(texte.strip())      # "Bonjour Dakar"    ← supprime les espaces
print(texte.strip().title()) # "Bonjour Dakar"
print("Dakar".replace("a", "@"))   # "D@k@r"
print("Dakar,Thiès,Ziguinchor".split(","))  # ['Dakar', 'Thiès', 'Ziguinchor']
print("Dakar" in "Capitale Dakar")  # True
```

### `bool` — Booléens

```python
est_admis = True
a_paye_frais = False

print(type(True))   # <class 'bool'>
print(1 == 1)       # True
print(1 == 2)       # False
print(10 > 5)       # True
```

### `None` — Absence de valeur

```python
resultat = None   # La variable existe mais n'a pas de valeur
print(resultat)   # None
print(type(None)) # <class 'NoneType'>

# Souvent utilisé comme valeur initiale
note_examen = None
# ... plus tard :
note_examen = 16.0
```

---

## 1.2.3 Règles de nommage et conventions

### Règles obligatoires

```python
# ✅ Noms valides
prenom = "Omar"
note_1 = 15
_variable_privee = 42
NomDeClasse = "Python"    # convention : PascalCase pour les classes

# ❌ Noms invalides — provoquent une erreur !
# 1variable = 10       # ne peut pas commencer par un chiffre
# note-examen = 15     # le tiret est interdit
# for = "boucle"       # for est un mot réservé Python
```

### Mots réservés Python (à ne pas utiliser comme noms)

```
False    None    True    and     as      assert  async
await    break   class   continue def     del     elif
else     except  finally for     from    global  if
import   in      is      lambda  nonlocal not    or
pass     raise   return  try     while   with    yield
```

### Convention snake_case

En Python, on utilise le **snake_case** : mots en minuscules séparés par des underscores `_`.

```python
# ✅ Convention Python (snake_case)
nom_etudiant = "Fatou"
note_moyenne_semestre = 14.5
nombre_etudiants_inscrits = 120

# ❌ Éviter
NomEtudiant = "Fatou"      # PascalCase → réservé aux classes
nomEtudiant = "Fatou"      # camelCase → convention JavaScript
```

---

## 1.2.4 Les opérateurs arithmétiques

```python
a = 17
b = 5

print(a + b)    # 22  Addition
print(a - b)    # 12  Soustraction
print(a * b)    # 85  Multiplication
print(a / b)    # 3.4 Division (toujours float)
print(a // b)   # 3   Division entière
print(a % b)    # 2   Modulo (reste)
print(a ** b)   # 1419857  Puissance

# Opérateurs d'assignation composés
x = 10
x += 5   # x = x + 5 → 15
x -= 3   # x = x - 3 → 12
x *= 2   # x = x * 2 → 24
x //= 5  # x = x // 5 → 4
print(x) # 4

# Application : calcul de note
note_cc = 14
note_exam = 16
note_finale = (note_cc * 0.4) + (note_exam * 0.6)
print(f"Note finale : {note_finale}")  # Note finale : 15.2
```

---

## 1.2.5 Les opérateurs de comparaison et logiques

### Opérateurs de comparaison

```python
a, b = 15, 12

print(a == b)   # False  (égal à)
print(a != b)   # True   (différent de)
print(a > b)    # True   (supérieur à)
print(a < b)    # False  (inférieur à)
print(a >= b)   # True   (supérieur ou égal)
print(a <= b)   # False  (inférieur ou égal)
```

### Opérateurs logiques

```python
# and → True si les DEUX conditions sont vraies
note = 14
age = 18
print(note >= 10 and age >= 18)    # True

# or → True si AU MOINS UNE condition est vraie
print(note >= 16 or age >= 18)     # True

# not → inverse la condition
est_absent = False
print(not est_absent)              # True

# Combinaison
admis = note >= 10 and not est_absent
print(admis)  # True
```

---

## 1.2.6 La fonction `input()` — lire une entrée utilisateur

```python
# input() AFFICHE un message et ATTEND que l'utilisateur tape quelque chose
prenom = input("Quel est ton prénom ? ")
print("Bonjour,", prenom, "!")

# IMPORTANT : input() renvoie TOUJOURS une chaîne (str)
# Même si l'utilisateur tape un nombre !
age_saisi = input("Quel est ton âge ? ")
print(type(age_saisi))   # <class 'str'> ← toujours une chaîne !
```

```{admonition} Piège classique des débutants
:class: warning
```python
# ❌ ERREUR : on ne peut pas faire d'arithmétique sur une chaîne
age = input("Âge : ")
annee_naissance = 2025 - age   # TypeError: unsupported operand type(s) for -: 'int' and 'str'
```
```

---

## 1.2.7 Conversions de types

```python
# str → int
age_str = "21"
age_int = int(age_str)
print(age_int + 1)   # 22

# str → float
note_str = "14.5"
note_float = float(note_str)
print(note_float + 0.5)   # 15.0

# int / float → str
score = 18
message = "Score : " + str(score)   # Obligatoire pour concaténer
print(message)   # Score : 18

# Lire un entier depuis input()
age = int(input("Ton âge : "))
annee_naissance = 2025 - age
print(f"Tu es né(e) vers {annee_naissance}")

# Conversion avec vérification
valeur = "abc"
try:
    nombre = int(valeur)
except ValueError:
    print(f'"{valeur}" n\'est pas un entier valide')
```

---

## 1.2.8 Les f-strings — affichage formaté

Les f-strings (introduites en Python 3.6) sont la façon moderne et lisible de formater du texte.

```python
prenom = "Ibrahima"
nom = "Sow"
note = 15.666666

# f-string : préfixe f devant la chaîne, variables entre {}
print(f"Étudiant : {prenom} {nom}")
print(f"Note : {note:.2f}")      # :.2f → 2 décimales
print(f"Note : {note:.0f}")      # :.0f → 0 décimale (entier)
print(f"Score en % : {note/20*100:.1f}%")

# Opérations dans les {}
a, b = 7, 3
print(f"{a} + {b} = {a + b}")
print(f"{a} * {b} = {a * b}")

# Alignement
print(f"{'Matière':<20} {'Note':>6}")   # aligné à gauche / droite
print(f"{'Mathématiques':<20} {16.5:>6.1f}")
print(f"{'Informatique':<20} {18.0:>6.1f}")
print(f"{'Gestion':<20} {13.5:>6.1f}")
```

Résultat :
```
Étudiant : Ibrahima Sow
Note : 15.67
Note : 16
Score en % : 78.3%
7 + 3 = 10
7 * 3 = 21
Matière                Note
Mathématiques          16.5
Informatique           18.0
Gestion                13.5
```

---

## Résumé de la leçon

```{admonition} Ce qu'il faut retenir
:class: tip

| Concept | Exemple | Notes |
|---------|---------|-------|
| Variable | `age = 21` | Affectation avec `=` |
| `int` | `45`, `-3`, `0` | Nombre entier |
| `float` | `14.5`, `3.14` | Nombre décimal |
| `str` | `"Bonjour"`, `'Dakar'` | Chaîne de caractères |
| `bool` | `True`, `False` | Booléen |
| `None` | `None` | Absence de valeur |
| `type()` | `type(42)` → `int` | Connaître le type |
| `input()` | `input("Prénom ? ")` | Lire au clavier (retourne str) |
| `int()` | `int("21")` → `21` | Convertir en entier |
| `float()` | `float("14.5")` → `14.5` | Convertir en flottant |
| f-string | `f"Bonjour {nom}"` | Formatage de texte |
```

---

## TP 2 — Calculatrice de moyenne CESAG

```{admonition} Exercice à faire en TD (45 minutes)
:class: warning

### Objectif
Créer un programme Python qui calcule et affiche la moyenne d'un étudiant.

### Consignes

Crée un fichier `calculatrice_notes.py` qui :

**1. Saisie des informations (5 pts)**
- Demande le prénom et le nom de l'étudiant
- Demande 5 notes (entre 0 et 20), converties en float

**2. Calculs (5 pts)**
- Calcule la moyenne générale
- Trouve la note la plus haute et la plus basse (sans utiliser `min()`/`max()` — juste des comparaisons)
- Calcule le pourcentage de réussite (note/20 × 100)

**3. Affichage du bulletin (5 pts)**
```
========================================
        BULLETIN DE NOTES — CESAG
========================================
Étudiant  : Amadou DIALLO
Semestre  : 1 — Année 2025-2026
----------------------------------------
Note 1    :  14.00 / 20
Note 2    :  16.50 / 20
Note 3    :  12.00 / 20
Note 4    :  18.00 / 20
Note 5    :  11.50 / 20
----------------------------------------
Moyenne   :  14.40 / 20  (72.0%)
Note max  :  18.00
Note min  :  11.50
========================================
Mention   : Bien
========================================
```

**4. La mention selon la moyenne (5 pts)**
- Moins de 10 : Insuffisant (rattrapage)
- 10 à 11.99 : Passable
- 12 à 13.99 : Assez Bien
- 14 à 15.99 : Bien
- 16 à 17.99 : Très Bien
- 18 à 20 : Excellent

### Bonus
Demander le coefficient de chaque matière et calculer la moyenne pondérée.
```
