# 1.1 Environnement de travail

```{admonition} Objectifs de cette leçon
:class: tip
À la fin de cette leçon, tu sauras :
- Installer Python 3 et vérifier que tout fonctionne
- Utiliser VS Code comme éditeur de code professionnel
- Naviguer dans le terminal (invite de commande)
- Créer et exécuter ton premier script Python
- Utiliser l'interpréteur interactif Python
```

---

## 1.1.1 Installer Python 3

### Télécharger Python

1. Va sur [python.org/downloads](https://www.python.org/downloads/)
2. Clique sur **"Download Python 3.12.x"** (la version stable la plus récente)
3. Lance l'installateur

```{admonition} Important — Windows
:class: warning
Sur Windows, **coche impérativement** la case **"Add Python to PATH"** avant de cliquer sur "Install Now". Sans ça, Python ne sera pas accessible depuis le terminal.
```

### Vérifier l'installation

Ouvre un terminal et tape :

```bash
python --version
# ou selon ton système :
python3 --version
```

Tu dois voir quelque chose comme :
```
Python 3.12.3
```

Si tu vois un message d'erreur, Python n'est pas dans le PATH → reinstalle en cochant bien la case.

---

## 1.1.2 Installer et configurer VS Code

### Télécharger VS Code

1. Va sur [code.visualstudio.com](https://code.visualstudio.com)
2. Télécharge la version pour ton OS (Windows / macOS / Linux)
3. Installe avec les options par défaut

### Extensions indispensables

Dans VS Code, clique sur l'icône **Extensions** (carré puzzle, `Ctrl+Shift+X`) et installe :

| Extension | Éditeur | Utilité |
|-----------|---------|---------|
| **Python** | Microsoft | Coloration, IntelliSense, débogage |
| **Pylance** | Microsoft | Autocomplétion intelligente |
| **Black Formatter** | Microsoft | Formatage automatique du code |
| **indent-rainbow** | oderwat | Visualise l'indentation (crucial en Python !) |

### L'interface VS Code

```
┌──────────────────────────────────────────────────────┐
│  Barre d'activité  │  Explorateur  │  Éditeur        │
│  (icônes gauche)   │  (fichiers)   │  (ton code)     │
│                    │               │                 │
│  📁 Fichiers       │ mon-projet/   │ print("Bonjour")│
│  🔍 Recherche      │  ├─ main.py   │                 │
│  🔧 Extensions     │  └─ data.py   │                 │
│                    │               │                 │
└──────────────────────────────────────────────────────┘
│  Terminal intégré (Ctrl+`) — exécute Python ici      │
└──────────────────────────────────────────────────────┘
```

### Raccourcis VS Code essentiels

| Raccourci | Action |
|-----------|--------|
| `Ctrl+`` ` | Ouvrir/fermer le terminal intégré |
| `Ctrl+S` | Sauvegarder |
| `Ctrl+Shift+P` | Palette de commandes |
| `Ctrl+/` | Commenter/décommenter une ligne |
| `Shift+Alt+F` | Formater le fichier |
| `F5` | Exécuter en mode débogage |
| `Ctrl+F5` | Exécuter sans débogage |

---

## 1.1.3 Le terminal — commandes de base

Le terminal (ou invite de commande) est l'outil qui te permet de **parler directement à ton ordinateur** par des commandes texte. En programmation, c'est incontournable.

```{admonition} Ouvrir le terminal
:class: tip
- **Windows** : `Win + R` → tape `cmd` ou `powershell` → Entrée
- **macOS** : `Cmd + Espace` → tape `terminal` → Entrée
- **Linux** : `Ctrl + Alt + T`
- **Dans VS Code** : `Ctrl + `` ` `` (backtick)
```

### Navigation dans les dossiers

```bash
# Afficher le dossier courant (Print Working Directory)
pwd
# Windows : cd (sans argument)

# Lister les fichiers du dossier courant
ls          # macOS / Linux
dir         # Windows

# Se déplacer dans un dossier (Change Directory)
cd Documents
cd "Mes Documents"   # Si le nom contient des espaces → guillemets

# Remonter d'un niveau (dossier parent)
cd ..

# Aller directement à l'accueil
cd ~        # macOS / Linux
cd %USERPROFILE%   # Windows

# Créer un dossier (MaKe DIRectory)
mkdir mon-projet

# Exemple de session complète
cd ~
mkdir cours-python
cd cours-python
```

### Créer un dossier de travail pour le cours

```bash
# Crée le dossier principal du cours
mkdir cours-python-cesag
cd cours-python-cesag
mkdir seance1
cd seance1
```

---

## 1.1.4 Créer et exécuter un premier script Python

### Étape 1 — Créer le fichier dans VS Code

1. Dans VS Code : **Fichier → Ouvrir le dossier** → sélectionne `cours-python-cesag/seance1`
2. Clique sur l'icône **Nouveau fichier** dans l'explorateur
3. Nomme-le `bonjour.py` (l'extension `.py` est obligatoire)

### Étape 2 — Écrire le code

```python
# Mon premier programme Python
# Fichier : bonjour.py

print("Bonjour, CESAG !")
print("Je commence à apprendre Python.")
print("Étudiant en L1 MIAGE — Dakar, Sénégal")
```

### Étape 3 — Exécuter le script

Dans le terminal intégré de VS Code :

```bash
python bonjour.py
# ou
python3 bonjour.py
```

**Résultat attendu :**
```
Bonjour, CESAG !
Je commence à apprendre Python.
Étudiant en L1 MIAGE — Dakar, Sénégal
```

```{admonition} Que se passe-t-il ?
:class: note
Python **lit ton fichier ligne par ligne** de haut en bas et **exécute** chaque instruction.
`print()` est une **fonction** qui affiche du texte dans le terminal.
Le texte entre guillemets `"..."` s'appelle une **chaîne de caractères** (string).
```

---

## 1.1.5 L'interpréteur interactif Python (REPL)

Le REPL (Read-Eval-Print Loop) permet de taper du Python directement et voir le résultat immédiatement — parfait pour expérimenter.

### Lancer le REPL

```bash
python
# ou
python3
```

Tu vois apparaître :
```
Python 3.12.3 (main, ...)
>>> 
```

Le `>>>` est l'**invite** — c'est là que tu tapes ton code.

### Utiliser le REPL

```python
>>> 2 + 3
5
>>> "Bonjour" + " " + "Dakar"
'Bonjour Dakar'
>>> 10 / 3
3.3333333333333335
>>> print("Je suis dans le REPL !")
Je suis dans le REPL !
>>> type(42)
<class 'int'>
>>> type("Python")
<class 'str'>
>>> exit()   # ou Ctrl+D pour quitter
```

```{admonition} REPL vs Script
:class: tip
- **REPL** → expérimenter, tester une idée rapidement
- **Script (.py)** → code à conserver, projet réel

Pense au REPL comme à une calculatrice, et au script comme à un programme complet.
```

---

## Résumé de la leçon

```{admonition} Ce qu'il faut retenir
:class: tip

| Outil | Rôle |
|-------|------|
| **Python 3** | Le langage de programmation |
| **VS Code** | L'éditeur où tu écris ton code |
| **Terminal** | L'outil pour exécuter tes scripts |
| **REPL** | L'interpréteur interactif pour tester |
| `python script.py` | Commande pour exécuter un script |
| `print("texte")` | Afficher du texte dans le terminal |
```

---

## TP 1 — Mon premier programme Python

```{admonition} Exercice à faire en TD (30 minutes)
:class: warning

### Objectif
Créer un programme Python qui se présente et effectue des calculs simples.

### Consignes

**1. Mise en place (obligatoire)**
- Crée un dossier `tp1/` dans ton dossier de cours
- Crée un fichier `presentation.py`
- Exécute-le depuis le terminal de VS Code

**2. Programme à réaliser**

Ton programme doit afficher :
```
=================================
   Bienvenue au CESAG — Python
=================================
Nom    : [Ton prénom et nom]
Filière: L1 MIAGE
Ville  : Dakar, Sénégal
=================================
```

Puis demander à l'utilisateur :
- Son prénom (`input()`)
- L'afficher dans un message de bienvenue personnalisé

Puis afficher une table de multiplication de 3 (de 1×3 à 10×3) en utilisant `print()`.

**3. Questions de réflexion**
- À quoi sert l'extension `.py` ?
- Quelle est la différence entre exécuter `python fichier.py` et ouvrir le REPL ?
- Comment afficher une ligne vide avec `print()` ?

### Critères
- Programme s'exécute sans erreur : 5 pts
- Affichage correct et lisible : 5 pts
- Utilisation de `input()` : 5 pts
- Table de multiplication correcte : 5 pts
```
