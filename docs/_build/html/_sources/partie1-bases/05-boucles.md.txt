# 1.5 Boucles et itérations

```{admonition} Objectifs de cette leçon
:class: tip
À la fin de cette leçon, tu sauras :
- Répéter des instructions avec `for` et `while`
- Utiliser `range()` pour générer des séquences de nombres
- Contrôler les boucles avec `break` et `continue`
- Écrire des boucles imbriquées
- Créer des listes concises avec les list comprehensions
```

---

## 1.5.1 La boucle `for` — itération sur une séquence

La boucle `for` parcourt **chaque élément** d'une séquence (liste, chaîne, tuple, dictionnaire…).

```python
# Parcourir une liste
etudiants = ["Amadou", "Fatou", "Omar", "Aïssatou", "Ibrahima"]

for etudiant in etudiants:
    print(f"Bonjour, {etudiant} !")

# Parcourir une chaîne de caractères
mot = "Python"
for lettre in mot:
    print(lettre, end=" ")   # P y t h o n
print()  # saut de ligne

# Parcourir un dictionnaire
etudiant = {"prenom": "Fatou", "age": 20, "filiere": "MIAGE"}

for cle in etudiant:               # parcourt les clés
    print(cle)

for cle, valeur in etudiant.items():  # parcourt les paires
    print(f"  {cle}: {valeur}")
```

### `enumerate()` — avoir l'index ET la valeur

```python
notes = [14.5, 16.0, 12.5, 18.0, 11.0]

for i, note in enumerate(notes):
    print(f"Note {i+1} : {note}/20")
# Note 1 : 14.5/20
# Note 2 : 16.0/20
# ...

# enumerate peut commencer à un index différent
for i, note in enumerate(notes, start=1):
    print(f"Note {i} : {note}/20")
```

### `zip()` — parcourir deux listes en parallèle

```python
etudiants = ["Amadou", "Fatou", "Omar"]
moyennes = [15.5, 18.0, 12.0]

for etudiant, moyenne in zip(etudiants, moyennes):
    print(f"{etudiant} : {moyenne}/20")
```

---

## 1.5.2 La fonction `range()`

`range()` génère une séquence de nombres entiers — très utilisée avec `for`.

```python
# range(fin)  → de 0 à fin-1
for i in range(5):
    print(i, end=" ")   # 0 1 2 3 4

print()

# range(début, fin)  → de début à fin-1
for i in range(1, 6):
    print(i, end=" ")   # 1 2 3 4 5

print()

# range(début, fin, pas)  → de début à fin-1 avec un pas
for i in range(0, 20, 5):
    print(i, end=" ")   # 0 5 10 15

print()

# Compter à rebours
for i in range(10, 0, -1):
    print(i, end=" ")   # 10 9 8 7 6 5 4 3 2 1

print("\nDécollage ! 🚀")
```

### Application : table de multiplication

```python
n = int(input("Table de multiplication de quel nombre ? "))
print(f"\n--- Table de {n} ---")
for i in range(1, 11):
    print(f"{n} × {i:2d} = {n * i:3d}")
```

---

## 1.5.3 La boucle `while`

La boucle `while` répète un bloc **tant qu'une condition est vraie**. Utilise-la quand tu ne sais pas à l'avance combien d'itérations tu auras besoin.

```python
# Compter jusqu'à 5
compteur = 1
while compteur <= 5:
    print(f"Compteur : {compteur}")
    compteur += 1   # INDISPENSABLE — sinon boucle infinie !

print("Boucle terminée")
```

### Saisie avec validation

```python
# Répéter la saisie jusqu'à obtenir une valeur valide
note = -1   # valeur initiale invalide pour entrer dans la boucle

while note < 0 or note > 20:
    note = float(input("Entrez une note (0 à 20) : "))
    if note < 0 or note > 20:
        print("❌ Note invalide. Recommencez.")

print(f"✅ Note validée : {note}/20")
```

### Menu interactif

```python
continuer = True

while continuer:
    print("\n=== Menu CESAG ===")
    print("1. Afficher les étudiants")
    print("2. Ajouter un étudiant")
    print("3. Calculer la moyenne")
    print("0. Quitter")
    
    choix = input("Votre choix : ")
    
    if choix == "1":
        print("→ Liste des étudiants...")
    elif choix == "2":
        print("→ Ajout d'étudiant...")
    elif choix == "3":
        print("→ Calcul de la moyenne...")
    elif choix == "0":
        continuer = False
        print("Au revoir !")
    else:
        print("Choix invalide. Réessayez.")
```

```{admonition} ⚠️ Boucle infinie
:class: warning
Si la condition du `while` reste toujours vraie, la boucle ne s'arrête jamais.

```python
# ❌ Boucle infinie — ne jamais faire ça sans break !
while True:
    print("Je tourne indéfiniment...")
```

Pour arrêter une boucle infinie : **Ctrl+C** dans le terminal.
```

---

## 1.5.4 `break` et `continue`

### `break` — sortir immédiatement de la boucle

```python
# Chercher un étudiant dans une liste
etudiants = ["Amadou", "Fatou", "Omar", "Aïssatou", "Ibrahima"]
recherche = "Omar"

for etudiant in etudiants:
    print(f"Vérification : {etudiant}")
    if etudiant == recherche:
        print(f"✅ Trouvé : {etudiant}")
        break   # Inutile de continuer la recherche
else:
    print("❌ Étudiant non trouvé")   # exécuté si pas de break
```

### `continue` — sauter l'itération courante

```python
# Afficher uniquement les notes ≥ 10
notes = [14.5, 8.0, 16.0, 5.5, 18.0, 9.0, 12.0]

print("Notes de passage :")
for note in notes:
    if note < 10:
        continue    # Sauter cette note et passer à la suivante
    print(f"  → {note}/20 ✅")
```

### Combinaison break + while True

```python
# Pattern courant : boucle infinie + break pour sortir
while True:
    valeur = input("Entrez 'fin' pour arrêter, ou un nombre : ")
    
    if valeur.lower() == "fin":
        print("Arrêt du programme")
        break
    
    try:
        nombre = float(valeur)
        print(f"Le carré de {nombre} est {nombre**2}")
    except ValueError:
        print("Ce n'est pas un nombre, réessayez.")
```

---

## 1.5.5 `else` sur une boucle

En Python, une boucle peut avoir un bloc `else` qui s'exécute **si la boucle s'est terminée normalement** (sans `break`).

```python
# Vérifier si un nombre est premier
n = int(input("Entrez un nombre : "))

for i in range(2, n):
    if n % i == 0:
        print(f"{n} n'est pas premier (divisible par {i})")
        break
else:
    print(f"{n} est un nombre premier ✅")
```

---

## 1.5.6 Boucles imbriquées

```python
# Table de multiplication complète
print("  │", end="")
for i in range(1, 11):
    print(f" {i:2d}", end="")
print("\n──┼" + "───" * 10)

for i in range(1, 11):
    print(f"{i:2d}│", end="")
    for j in range(1, 11):
        print(f" {i*j:2d}", end="")
    print()   # saut de ligne en fin de ligne

# Motif en étoiles
n = 5
for i in range(1, n+1):
    print("★ " * i)
```

Résultat du motif :
```
★ 
★ ★ 
★ ★ ★ 
★ ★ ★ ★ 
★ ★ ★ ★ ★ 
```

---

## 1.5.7 Les compréhensions de liste (list comprehensions)

Une façon élégante et concise de créer des listes.

```python
# Syntaxe : [expression for element in iterable if condition]

# Carrés de 1 à 10
carres = [i**2 for i in range(1, 11)]
print(carres)  # [1, 4, 9, 16, 25, 36, 49, 64, 81, 100]

# Notes en dessus de la moyenne
notes = [14.5, 8.0, 16.0, 5.5, 18.0, 9.0, 12.0]
notes_passage = [n for n in notes if n >= 10]
print(notes_passage)  # [14.5, 16.0, 18.0, 12.0]

# Transformer des données
etudiants = ["amadou", "fatou", "omar"]
en_majuscules = [nom.title() for nom in etudiants]
print(en_majuscules)  # ['Amadou', 'Fatou', 'Omar']

# Avec condition
notes = [14.5, 8.0, 16.0, 5.5, 18.0]
mentions = ["Bien" if n >= 14 else "Passable" if n >= 10 else "Insuffisant" for n in notes]
print(mentions)  # ['Bien', 'Insuffisant', 'Bien', 'Insuffisant', 'Bien']
```

```{admonition} Compréhension vs boucle classique
:class: note
```python
# Ces deux codes font la même chose :

# Boucle classique
carres = []
for i in range(1, 6):
    carres.append(i**2)

# List comprehension (plus court, plus "pythonique")
carres = [i**2 for i in range(1, 6)]
```

Utilise les list comprehensions pour des transformations **simples**. Pour des logiques complexes, la boucle classique reste plus lisible.
```

---

## Résumé de la leçon

```{admonition} Ce qu'il faut retenir
:class: tip

```python
# for — nombre d'itérations connu ou séquence à parcourir
for element in sequence:
    ...

for i in range(début, fin, pas):
    ...

# while — répéter tant qu'une condition est vraie
while condition:
    ...

# Contrôle de boucle
break     # sortir de la boucle
continue  # passer à l'itération suivante

# Helpers
enumerate(liste)         # → (index, valeur)
zip(liste1, liste2)      # → (val1, val2) en parallèle

# List comprehension
[expr for x in iter]
[expr for x in iter if condition]
```
```

---

## TP 5 — Jeu du plus ou moins

```{admonition} Exercice à faire en TD (45 minutes)
:class: warning

### Objectif
Créer un jeu interactif en utilisant les boucles et les conditions.

### Consignes

Crée `jeu_plus_ou_moins.py` :

**1. Le jeu de base (8 pts)**
- L'ordinateur choisit un nombre aléatoire entre 1 et 100 (utilise `import random` et `random.randint(1, 100)`)
- Le joueur a **7 tentatives** pour deviner
- Après chaque essai, afficher "Plus grand !", "Plus petit !" ou "Bravo !"
- Afficher le nombre de tentatives utilisées

**2. Gestion des erreurs (4 pts)**
- Si le joueur tape autre chose qu'un entier, afficher un message d'erreur (cette tentative n'est pas comptée)
- Si le joueur tape un nombre hors de [1, 100], afficher un avertissement

**3. Rejouer (4 pts)**
- À la fin (victoire ou défaite), demander "Rejouer ? (oui/non)"
- Compter et afficher les statistiques (parties jouées, gagnées, perdues)

**4. Affichage amélioré (4 pts)**
Exemple d'affichage :
```
╔════════════════════════════════╗
║    JEU : PLUS OU MOINS 🎲     ║
║    Trouvez le nombre (1-100)   ║
╚════════════════════════════════╝

Tentative 1/7 → Votre réponse : 50
  📉 Plus petit !

Tentative 2/7 → Votre réponse : 25
  📈 Plus grand !

Tentative 3/7 → Votre réponse : 37
  🎉 BRAVO ! Trouvé en 3 tentatives !
```

### Bonus
Ajouter un système de score basé sur le nombre de tentatives :
- 1 tentative = 100 pts, 2 = 90 pts, ..., 7 = 40 pts
- Afficher un classement des meilleures parties
```
