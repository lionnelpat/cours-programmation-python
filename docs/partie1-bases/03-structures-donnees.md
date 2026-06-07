# 1.3 Structures de données

```{admonition} Objectifs de cette leçon
:class: tip
À la fin de cette leçon, tu sauras :
- Créer et manipuler des listes, tuples, dictionnaires et ensembles
- Choisir la bonne structure selon la situation
- Utiliser le slicing pour extraire des sous-séquences
- Itérer sur les différentes structures de données
```

---

## 1.3.1 Les listes `list`

Une liste est une **collection ordonnée et modifiable** d'éléments. C'est la structure la plus utilisée en Python.

```python
# Créer une liste
etudiants = ["Amadou", "Fatou", "Omar", "Aïssatou", "Ibrahima"]
notes = [14.5, 16.0, 12.5, 18.0, 11.0]
mixte = [1, "Python", True, 3.14, None]  # une liste peut contenir n'importe quoi

# Liste vide
liste_vide = []
aussi_vide = list()

print(etudiants)        # ['Amadou', 'Fatou', 'Omar', 'Aïssatou', 'Ibrahima']
print(len(etudiants))   # 5  ← nombre d'éléments
```

### Accès aux éléments — index

```python
etudiants = ["Amadou", "Fatou", "Omar", "Aïssatou", "Ibrahima"]
#  index :      0         1       2         3           4
# index négatif: -5      -4      -3        -2          -1

print(etudiants[0])    # Amadou   ← premier élément (index 0 !)
print(etudiants[2])    # Omar
print(etudiants[-1])   # Ibrahima ← dernier élément
print(etudiants[-2])   # Aïssatou

# Modifier un élément
etudiants[1] = "Fatoumata"
print(etudiants)  # ['Amadou', 'Fatoumata', 'Omar', 'Aïssatou', 'Ibrahima']
```

### Vérifier si un élément est dans la liste

```python
etudiants = ["Amadou", "Fatou", "Omar"]

print("Omar" in etudiants)       # True
print("Moussa" in etudiants)     # False
print("Moussa" not in etudiants) # True
```

---

## 1.3.2 Méthodes des listes

```python
notes = [14.5, 16.0, 12.5]

# Ajouter à la fin
notes.append(18.0)
print(notes)   # [14.5, 16.0, 12.5, 18.0]

# Insérer à un index précis
notes.insert(1, 15.5)   # insérer 15.5 à l'index 1
print(notes)   # [14.5, 15.5, 16.0, 12.5, 18.0]

# Supprimer par valeur
notes.remove(12.5)
print(notes)   # [14.5, 15.5, 16.0, 18.0]

# Supprimer par index (et récupérer la valeur)
note_supprimee = notes.pop(0)   # supprime l'index 0
print(note_supprimee)   # 14.5
print(notes)            # [15.5, 16.0, 18.0]

# Supprimer le dernier élément
notes.pop()     # sans argument → supprime le dernier
print(notes)    # [15.5, 16.0]

# Trier
notes = [14.5, 9.0, 18.0, 12.5, 16.0]
notes.sort()              # tri croissant (modifie la liste)
print(notes)              # [9.0, 12.5, 14.5, 16.0, 18.0]
notes.sort(reverse=True)  # tri décroissant
print(notes)              # [18.0, 16.0, 14.5, 12.5, 9.0]

# Trier sans modifier (retourne une nouvelle liste)
notes_originales = [14.5, 9.0, 18.0]
notes_triees = sorted(notes_originales)
print(notes_originales)   # [14.5, 9.0, 18.0]  ← inchangé
print(notes_triees)       # [9.0, 14.5, 18.0]

# Autres méthodes utiles
print(notes.count(16.0))  # combien de fois 16.0 apparaît
print(notes.index(14.5))  # index de la valeur 14.5
notes.reverse()           # inverser l'ordre
notes_copy = notes.copy() # copie la liste
notes.clear()             # vide la liste
```

---

## 1.3.3 Le slicing — extraire des sous-séquences

Le slicing permet d'extraire une **portion** d'une liste (ou d'une chaîne).

```
liste[début:fin:pas]
       ↑      ↑   ↑
       |      |   Optionnel : incrément (défaut = 1)
       |      Index de fin (EXCLU)
       Index de début (inclus, défaut = 0)
```

```python
notes = [14.5, 16.0, 12.5, 18.0, 11.0, 15.5, 9.0]
#index :   0     1     2     3     4     5     6

print(notes[1:4])    # [16.0, 12.5, 18.0]  ← index 1, 2, 3 (4 exclu)
print(notes[:3])     # [14.5, 16.0, 12.5]  ← du début à 2 (3 exclu)
print(notes[4:])     # [11.0, 15.5, 9.0]   ← de 4 à la fin
print(notes[:])      # copie toute la liste
print(notes[::2])    # [14.5, 12.5, 11.0, 9.0] ← un sur deux
print(notes[::-1])   # [9.0, 15.5, 11.0, 18.0, 12.5, 16.0, 14.5] ← inversé

# Même logique sur les chaînes
mot = "Programmation"
print(mot[0:4])   # Prog
print(mot[-4:])   # tion
print(mot[::-1])  # noitammargorP  ← mot à l'envers
```

---

## 1.3.4 Les tuples `tuple`

Un tuple est une **collection ordonnée et immuable** — on ne peut pas le modifier après création.

```python
# Créer un tuple (parenthèses ou sans)
coordonnees_dakar = (14.6928, -17.4467)  # latitude, longitude
couleurs_cesag = ("vert", "orange", "blanc")
etudiant = ("Amadou", "Diallo", 21, "MIAGE")

print(coordonnees_dakar[0])   # 14.6928
print(len(couleurs_cesag))    # 3

# ❌ Impossible de modifier
# couleurs_cesag[0] = "bleu"  # TypeError: 'tuple' object does not support item assignment

# ✅ Déstructuration (unpacking)
lat, lon = coordonnees_dakar
print(f"Latitude : {lat}, Longitude : {lon}")

prenom, nom, age, filiere = etudiant
print(f"{prenom} {nom}, {age} ans, {filiere}")

# Tuple avec un seul élément (attention à la virgule !)
pas_un_tuple = (42)    # juste un int entre parenthèses
un_tuple = (42,)       # un tuple d'un seul élément
print(type(pas_un_tuple))  # <class 'int'>
print(type(un_tuple))      # <class 'tuple'>
```

```{admonition} Quand utiliser un tuple ?
:class: note
Utilise un tuple quand les données **ne doivent pas changer** :
- Coordonnées GPS
- Jours de la semaine
- Couleurs d'une charte graphique
- Valeurs de retour multiples d'une fonction
```

---

## 1.3.5 Les dictionnaires `dict`

Un dictionnaire stocke des données sous forme de **paires clé → valeur**. C'est parfait pour représenter un objet réel.

```python
# Créer un dictionnaire
etudiant = {
    "prenom": "Fatou",
    "nom": "Diallo",
    "age": 20,
    "filiere": "MIAGE",
    "notes": [14.5, 16.0, 18.0],
    "inscrit": True
}

# Accéder à une valeur par sa clé
print(etudiant["prenom"])   # Fatou
print(etudiant["notes"])    # [14.5, 16.0, 18.0]
print(etudiant["notes"][1]) # 16.0  ← accès à un élément de la liste

# Modifier une valeur
etudiant["age"] = 21
print(etudiant["age"])  # 21

# Ajouter une nouvelle paire
etudiant["email"] = "fatou.diallo@cesag.sn"
print(etudiant["email"])

# Supprimer une paire
del etudiant["inscrit"]

# Accès sécurisé avec get() — évite les erreurs si la clé n'existe pas
print(etudiant.get("telephone"))          # None (pas d'erreur)
print(etudiant.get("telephone", "N/A"))   # "N/A"  (valeur par défaut)

# Vérifier si une clé existe
print("prenom" in etudiant)   # True
print("age" in etudiant)      # True
print("salaire" in etudiant)  # False
```

### Dictionnaires imbriqués

```python
# Un dictionnaire peut contenir d'autres dictionnaires
promotion = {
    "etudiant1": {
        "prenom": "Amadou",
        "notes": {"maths": 16, "info": 18, "gestion": 14}
    },
    "etudiant2": {
        "prenom": "Aïssatou",
        "notes": {"maths": 14, "info": 16, "gestion": 15}
    }
}

# Accès imbriqué
note_info_amadou = promotion["etudiant1"]["notes"]["info"]
print(note_info_amadou)  # 18
```

---

## 1.3.6 Méthodes des dictionnaires

```python
etudiant = {"prenom": "Omar", "age": 22, "filiere": "MIAGE"}

# Obtenir toutes les clés
print(etudiant.keys())    # dict_keys(['prenom', 'age', 'filiere'])

# Obtenir toutes les valeurs
print(etudiant.values())  # dict_values(['Omar', 22, 'MIAGE'])

# Obtenir les paires (clé, valeur)
print(etudiant.items())
# dict_items([('prenom', 'Omar'), ('age', 22), ('filiere', 'MIAGE')])

# Itérer sur les clés
for cle in etudiant:
    print(f"{cle} → {etudiant[cle]}")

# Itérer sur les paires
for cle, valeur in etudiant.items():
    print(f"{cle} : {valeur}")

# Fusionner deux dictionnaires (Python 3.9+)
info_base = {"prenom": "Omar", "age": 22}
info_supp = {"email": "omar@cesag.sn", "filiere": "MIAGE"}
profil_complet = info_base | info_supp
print(profil_complet)
```

---

## 1.3.7 Les ensembles `set`

Un ensemble est une **collection non ordonnée sans doublons**. Parfait pour les opérations ensemblistes (union, intersection…).

```python
# Créer un ensemble
villes = {"Dakar", "Thiès", "Kaolack", "Ziguinchor"}
autres_villes = {"Saint-Louis", "Thiès", "Touba"}

# Pas de doublons automatiquement
notes = {14, 16, 14, 18, 16, 12}
print(notes)   # {16, 18, 12, 14}  ← l'ordre n'est pas garanti

# Ajouter / supprimer
villes.add("Touba")
villes.discard("Kaolack")   # ne lève pas d'erreur si absent
villes.remove("Thiès")      # lève KeyError si absent

# Opérations ensemblistes
cours_s1 = {"Maths", "Info", "Gestion", "Anglais"}
cours_s2 = {"Info", "Statistiques", "Gestion", "Droit"}

print(cours_s1 & cours_s2)   # {'Info', 'Gestion'}          ← intersection
print(cours_s1 | cours_s2)   # union de tous les cours
print(cours_s1 - cours_s2)   # {'Maths', 'Anglais'}         ← différence
print(cours_s1 ^ cours_s2)   # différence symétrique

# Éliminer les doublons d'une liste
liste_avec_doublons = [1, 2, 2, 3, 3, 3, 4]
sans_doublons = list(set(liste_avec_doublons))
print(sans_doublons)   # [1, 2, 3, 4]
```

---

## 1.3.8 Quand utiliser quelle structure ?

| Structure | Ordonnée | Modifiable | Doublons | Cas d'usage |
|-----------|----------|------------|----------|-------------|
| `list` | ✅ | ✅ | ✅ | Collection d'éléments, notes, étudiants |
| `tuple` | ✅ | ❌ | ✅ | Données fixes, coordonnées, valeurs de retour |
| `dict` | ✅ (Python 3.7+) | ✅ | Clés uniques | Objet structuré (étudiant, produit…) |
| `set` | ❌ | ✅ | ❌ | Unicité, opérations ensemblistes |

```python
# ✅ liste → collection ordonnée de notes
notes_semestre = [14.5, 16.0, 12.5, 18.0, 11.0]

# ✅ tuple → données fixes (jours de cours)
jours_cours = ("Lundi", "Mercredi", "Jeudi", "Vendredi")

# ✅ dict → profil structuré d'un étudiant
etudiant = {"prenom": "Amadou", "note": 16.5, "filiere": "MIAGE"}

# ✅ set → liste d'étudiants sans doublon
etudiants_presents = {"Amadou", "Fatou", "Omar"}
```

---

## Résumé de la leçon

```{admonition} Ce qu'il faut retenir
:class: tip

| Structure | Syntaxe | Accès | Modification |
|-----------|---------|-------|-------------|
| `list` | `[a, b, c]` | `lst[0]`, `lst[-1]` | `.append()`, `.remove()` |
| `tuple` | `(a, b, c)` | `tup[0]` | Impossible |
| `dict` | `{"cle": val}` | `d["cle"]`, `d.get("cle")` | `d["cle"] = val` |
| `set` | `{a, b, c}` | — (pas d'index) | `.add()`, `.discard()` |

Slicing : `liste[début:fin:pas]` — l'index de fin est **exclu**
```

---

## TP 3 — Annuaire étudiant CESAG

```{admonition} Exercice à faire en TD (45 minutes)
:class: warning

### Objectif
Créer un mini-annuaire d'étudiants en utilisant listes et dictionnaires.

### Consignes

Crée `annuaire.py` qui gère une liste de 5 étudiants.

**1. Initialisation (5 pts)**
Crée une liste `promotions` contenant 5 dictionnaires, chacun avec :
- `prenom`, `nom`, `age`, `filiere` (MIAGE ou TBFA ou MBA)
- `notes` : liste de 4 notes

**2. Affichage de l'annuaire (5 pts)**
Affiche un tableau formaté :
```
╔══════════════════════════════════════════════════╗
║         ANNUAIRE L1 MIAGE — CESAG 2025          ║
╠═══════════════════╦═══════╦══════════╦══════════╣
║ Étudiant          ║  Âge  ║ Filière  ║ Moyenne  ║
╠═══════════════════╬═══════╬══════════╬══════════╣
║ Amadou DIALLO     ║  21   ║  MIAGE   ║  15.50   ║
...
╚═══════════════════╩═══════╩══════════╩══════════╝
```

**3. Recherche (5 pts)**
- Demander un prénom à rechercher
- Afficher les informations de l'étudiant trouvé ou "Étudiant non trouvé"

**4. Statistiques (5 pts)**
- Afficher la liste des matières sans doublons (utiliser un `set`)
- Afficher l'étudiant avec la meilleure moyenne
- Afficher la moyenne générale de la promotion

### Bonus
Permettre d'ajouter un nouvel étudiant en fin de programme.
```
