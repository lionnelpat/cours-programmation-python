# 1.4 Structures conditionnelles

```{admonition} Objectifs de cette leçon
:class: tip
À la fin de cette leçon, tu sauras :
- Contrôler le flux d'exécution avec if, elif, else
- Combiner plusieurs conditions avec les opérateurs logiques
- Utiliser les opérateurs `in` et `not in`
- Écrire des conditions ternaires concises
- Imbriquer des conditions pour des logiques complexes
```

---

## 1.4.1 L'instruction `if`

Le `if` permet d'exécuter un bloc de code **seulement si une condition est vraie**.

```python
note = 15

if note >= 10:
    print("Admis !")  # Ce code s'exécute car 15 >= 10 est True
    
print("Fin du programme")  # Ce code s'exécute toujours
```

```{admonition} L'indentation en Python — OBLIGATOIRE
:class: warning
En Python, le bloc **if** est délimité par l'**indentation** (décalage vers la droite), pas par des accolades `{}` comme en Java ou JavaScript.

```python
if note >= 10:
    print("Admis")    # ← 4 espaces → dans le bloc if
    print("Bravo !")  # ← 4 espaces → aussi dans le bloc if
print("Fin")          # ← pas d'indentation → hors du bloc if
```

La convention Python est **4 espaces** (VS Code le fait automatiquement avec la touche Tab).
```

---

## 1.4.2 `if / else`

Le `else` définit ce qui se passe quand la condition est **fausse**.

```python
note = 8

if note >= 10:
    print(f"{note}/20 → Admis")
    print("Passage en année supérieure ✅")
else:
    print(f"{note}/20 → Non admis")
    print("Rattrapage nécessaire ❌")
```

### Exemple : parité d'un nombre

```python
nombre = int(input("Entrez un nombre : "))

if nombre % 2 == 0:
    print(f"{nombre} est pair")
else:
    print(f"{nombre} est impair")
```

---

## 1.4.3 `if / elif / else` — conditions multiples

`elif` (contraction de "else if") permet de tester plusieurs conditions dans l'ordre.

```python
note = float(input("Entrez votre note (0-20) : "))

if note >= 18:
    mention = "Très Honorable"
elif note >= 16:
    mention = "Honorable"
elif note >= 14:
    mention = "Bien"
elif note >= 12:
    mention = "Assez Bien"
elif note >= 10:
    mention = "Passable"
else:
    mention = "Insuffisant — Rattrapage"

print(f"Note : {note}/20 — Mention : {mention}")
```

```{admonition} Comment ça fonctionne ?
:class: note
Python teste les conditions **de haut en bas** et s'arrête dès qu'une condition est `True`. Le bloc `else` est le "sinon tout le reste".

Si `note = 17`, Python teste :
1. `note >= 18` → False (17 < 18)
2. `note >= 16` → **True** → affiche "Honorable" → s'arrête
Les conditions suivantes ne sont **pas testées**.
```

### Exemple complet : système de tarification

```python
age = int(input("Âge : "))
est_etudiant = input("Étudiant ? (oui/non) : ").lower() == "oui"

if age < 6:
    tarif = 0
    categorie = "Gratuit (enfant -6 ans)"
elif age < 12:
    tarif = 500
    categorie = "Tarif enfant"
elif est_etudiant:
    tarif = 1500
    categorie = "Tarif étudiant"
elif age >= 65:
    tarif = 1500
    categorie = "Tarif senior"
else:
    tarif = 2500
    categorie = "Tarif adulte"

print(f"Catégorie : {categorie}")
print(f"Tarif : {tarif} FCFA")
```

---

## 1.4.4 Les opérateurs `in` et `not in`

Ces opérateurs vérifient si un élément est présent (ou non) dans une séquence.

```python
# Vérifier dans une liste
filieres_valides = ["MIAGE", "TBFA", "MBA", "DTS", "DFIP"]

filiere_choisie = input("Quelle filière ? ").upper()

if filiere_choisie in filieres_valides:
    print(f"✅ La filière {filiere_choisie} est disponible au CESAG")
else:
    print(f"❌ La filière {filiere_choisie} n'existe pas au CESAG")
    print(f"   Filières disponibles : {', '.join(filieres_valides)}")

# Vérifier dans une chaîne
email = "amadou@cesag.sn"
if "@" in email and "." in email:
    print("Format email valide")
else:
    print("Format email invalide")

# Vérifier dans un dictionnaire (cherche dans les CLÉS)
etudiant = {"prenom": "Fatou", "age": 20, "filiere": "MIAGE"}
if "age" in etudiant:
    print(f"Âge connu : {etudiant['age']}")
```

---

## 1.4.5 L'expression conditionnelle ternaire

Une façon compacte d'écrire un `if/else` simple sur une seule ligne.

```python
# Syntaxe : valeur_si_vrai if condition else valeur_si_faux

note = 15
statut = "Admis" if note >= 10 else "Recalé"
print(statut)  # Admis

# Exemples pratiques
age = 20
tarif = 1500 if age < 26 else 2500

nombre = -7
valeur_absolue = nombre if nombre >= 0 else -nombre
print(valeur_absolue)  # 7

# Dans un f-string
score = 14
print(f"Résultat : {'Réussi ✅' if score >= 10 else 'Échoué ❌'}")
```

```{admonition} Conseil d'utilisation
:class: tip
Utilise la forme ternaire uniquement pour des cas **simples** (une seule décision). Pour des logiques complexes, préfère le `if/elif/else` classique pour la lisibilité.
```

---

## 1.4.6 Combinaison de conditions

```python
# Conditions composées avec and, or, not
age = 21
a_carte_etudiant = True
solde_compte = 5000

# and → toutes les conditions doivent être vraies
if age >= 18 and a_carte_etudiant and solde_compte >= 2000:
    print("Inscription validée")

# or → au moins une condition doit être vraie
if age < 12 or age >= 65:
    print("Tarif réduit accordé")

# not → inverse la condition
est_absent = False
if not est_absent:
    print("L'étudiant est présent")

# Combinaisons complexes (utiliser des parenthèses pour la clarté)
note_cc = 12
note_exam = 8
admis = (note_cc >= 10 and note_exam >= 8) or (note_cc + note_exam) / 2 >= 10
print(f"Admis : {admis}")
```

### Ordre de priorité des opérateurs logiques

```
not  >  and  >  or
```

```python
# Sans parenthèses → peut être ambigu
print(True or False and False)   # True  (and évalué avant or)
print((True or False) and False) # False (parenthèses changent l'ordre)

# ✅ Toujours mettre des parenthèses pour la clarté
admis = (note_cc >= 10) and (note_exam >= 8)
```

---

## 1.4.7 Imbrication de conditions

```python
# Un if peut contenir d'autres if à l'intérieur
note = 15.5
est_assidu = True
a_rendu_projet = True

if note >= 10:
    print("Admis en première lecture")
    
    if note >= 14:
        if est_assidu and a_rendu_projet:
            print("Éligible à la mention Bien+ avec tous les critères")
        else:
            print("Mention Bien — mais critères incomplets")
    else:
        print("Passage sans mention particulière")
else:
    print("Non admis — session de rattrapage")
    
    if note >= 8:
        print("Peut se présenter au rattrapage")
    else:
        print("Redoublement recommandé")
```

```{admonition} Conseil de style — éviter les imbrications profondes
:class: tip
Les imbrications de plus de 2 niveaux rendent le code difficile à lire. Préfère utiliser des `elif` ou décomposer en fonctions.

```python
# ❌ Trop imbriqué
if condition1:
    if condition2:
        if condition3:
            action()

# ✅ Plus lisible avec elif ou and
if condition1 and condition2 and condition3:
    action()
```
```

---

## Résumé de la leçon

```{admonition} Ce qu'il faut retenir
:class: tip

```python
# Structure if / elif / else
if condition1:
    # exécuté si condition1 est True
elif condition2:
    # exécuté si condition1 False ET condition2 True
else:
    # exécuté si toutes les conditions sont False

# Opérateurs logiques
and   # vrai si les DEUX côtés sont vrais
or    # vrai si AU MOINS UN côté est vrai
not   # inverse la valeur booléenne

# Opérateurs de test de présence
"x" in liste     # True si x est dans la liste
"x" not in liste # True si x n'est pas dans la liste

# Ternaire
valeur = "oui" if condition else "non"
```
```

---

## TP 4 — Système de notes et mentions

```{admonition} Exercice à faire en TD (45 minutes)
:class: warning

### Objectif
Créer un système complet d'évaluation des étudiants.

### Consignes

Crée `systeme_notes.py` qui :

**1. Saisie et validation (5 pts)**
- Demande le prénom et nom de l'étudiant
- Demande 6 notes avec coefficients :
  - Mathématiques (coef 4), Informatique (coef 4), Gestion (coef 3)
  - Anglais (coef 2), Droit (coef 2), Sport (coef 1)
- Valide que chaque note est entre 0 et 20 (`if note < 0 or note > 20`)

**2. Calculs et décision (5 pts)**
- Calcule la moyenne pondérée
- Détermine la mention
- Détermine si l'étudiant :
  - Est **admis directement** (moyenne ≥ 10, aucune note < 5)
  - Va en **rattrapage** (moyenne ≥ 8 OU une seule note < 10)
  - **Redouble** (moyenne < 8 OU plus de 2 notes < 5)

**3. Bulletin formaté (5 pts)**
Affiche un bulletin complet avec toutes les notes, coefficients, points obtenus et la décision finale.

**4. Classement (5 pts)**
Affiche les filières du CESAG et demande à l'étudiant s'il est dans une filière valide. Si sa moyenne est ≥ 14, lui proposer de changer de filière pour un parcours renforcé.

### Bonus
Boucle sur plusieurs étudiants et affiche un classement final.
```
