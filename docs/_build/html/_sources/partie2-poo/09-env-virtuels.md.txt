# 2.1 Environnements virtuels et pip

```{admonition} Objectifs de cette leçon
:class: tip
À la fin de cette leçon, tu sauras :
- Expliquer l'utilité des environnements virtuels
- Créer, activer et désactiver un environnement virtuel avec `venv`
- Installer, lister et désinstaller des paquets avec `pip`
- Gérer les dépendances avec `requirements.txt`
- Configurer VS Code pour utiliser l'environnement virtuel
```

---

## 2.1.1 Pourquoi les environnements virtuels ?

### Le problème sans environnement virtuel

Imagine que tu travailles sur deux projets Python :
- **Projet A** (site web) : utilise Django **version 4.2**
- **Projet B** (analyse de données) : utilise Django **version 3.2** (ancienne API)

Si tu installes Django 4.2 pour le projet A, ça casse le projet B — et vice versa.

**L'environnement virtuel résout ce problème** : c'est une **installation Python isolée** par projet, avec ses propres paquets et versions.

```
Sans environnements virtuels :           Avec environnements virtuels :
                                         
┌─────────────────────────────┐         ┌──────────────────┐  ┌──────────────────┐
│     Installation Python     │         │   Env projet A   │  │   Env projet B   │
│     GLOBALE du système      │         │  Django 4.2 ✅   │  │  Django 3.2 ✅   │
│  Django 4.2 OU Django 3.2   │         │  pandas 2.0 ✅   │  │  numpy 1.24 ✅   │
│  → conflit insoluble ! ❌   │         └──────────────────┘  └──────────────────┘
└─────────────────────────────┘                   (isolation totale)
```

### Règle d'or

```{admonition} Bonne pratique — Un environnement virtuel par projet
:class: tip
**Toujours** créer un environnement virtuel au début de chaque nouveau projet Python. C'est la norme dans l'industrie.
```

---

## 2.1.2 Créer un environnement virtuel avec `venv`

`venv` est le module standard Python pour créer des environnements virtuels — pas besoin d'installer quoi que ce soit.

```bash
# 1. Se placer dans le dossier du projet
cd mon-projet-cesag

# 2. Créer l'environnement virtuel (nommé '.venv' par convention)
python -m venv .venv
# Sur certains systèmes :
python3 -m venv .venv

# Ce qui a été créé :
# mon-projet-cesag/
# ├── .venv/              ← le dossier de l'environnement virtuel
# │   ├── bin/            ← Python, pip, scripts
# │   ├── include/        ← fichiers C
# │   └── lib/            ← paquets installés
# └── ... (tes fichiers de code)
```

```{admonition} Nommage de l'environnement
:class: note
Par convention, l'environnement virtuel s'appelle `.venv` (avec un point = fichier caché). On peut aussi voir `env`, `venv`, `.env`. Le `.venv` est recommandé car VS Code le détecte automatiquement.

**Ne jamais committer `.venv` dans Git** → ajoute `.venv/` dans `.gitignore`.
```

---

## 2.1.3 Activer et désactiver l'environnement

L'activation change le `python` et le `pip` utilisés pour pointer vers l'environnement virtuel.

### Activation

```bash
# macOS / Linux
source .venv/bin/activate

# Windows (PowerShell)
.venv\Scripts\Activate.ps1

# Windows (Invite de commande)
.venv\Scripts\activate.bat
```

Après activation, tu verras `(.venv)` au début de l'invite :

```
(.venv) amadou@cesag:~/mon-projet$
```

### Vérifier que l'environnement est actif

```bash
# Vérifier quel Python est utilisé
which python         # → /home/amadou/mon-projet/.venv/bin/python
python --version     # → Python 3.12.3

# Vérifier les paquets installés (seulement les essentiels de base)
pip list
# Package Version
# ------- -------
# pip     24.0
```

### Désactivation

```bash
deactivate
# Le (.venv) disparaît — on est retourné au Python système
```

---

## 2.1.4 Installer des paquets avec `pip`

**pip** (Package Installer for Python) est l'outil standard pour installer des paquets depuis [PyPI](https://pypi.org) (Python Package Index — plus de 500 000 paquets !).

```bash
# ⚠️ TOUJOURS activer l'environnement virtuel avant d'installer !
source .venv/bin/activate

# Installer un paquet
pip install pandas
pip install numpy
pip install requests

# Installer une version spécifique
pip install pandas==2.0.3
pip install "pandas>=2.0,<3.0"   # versions compatibles

# Installer plusieurs paquets à la fois
pip install pandas numpy matplotlib

# Mettre à jour un paquet
pip install --upgrade pandas

# Désinstaller
pip uninstall numpy

# Lister les paquets installés
pip list

# Voir les détails d'un paquet
pip show pandas
```

### Chercher un paquet

```bash
# Sur le site : https://pypi.org
# Ou depuis le terminal :
pip search pandas   # ⚠️ désactivé dans les nouvelles versions de pip → utiliser PyPI
```

---

## 2.1.5 Sauvegarder les dépendances : `requirements.txt`

Le fichier `requirements.txt` liste toutes les dépendances du projet — il permet à un autre développeur de recréer le même environnement exactement.

```bash
# Générer requirements.txt depuis l'environnement actif
pip freeze > requirements.txt

# Contenu de requirements.txt :
# numpy==1.26.4
# pandas==2.2.1
# python-dateutil==2.9.0
# ...
```

```bash
# Sur un nouvel ordinateur — recréer l'environnement
python -m venv .venv
source .venv/bin/activate   # ou .venv\Scripts\activate sur Windows
pip install -r requirements.txt   # installe tout d'un coup
```

### Workflow complet d'un projet Python professionnel

```bash
# Initialisation du projet (une seule fois)
mkdir mon-projet
cd mon-projet
python -m venv .venv
source .venv/bin/activate
pip install pandas requests   # installer les dépendances
pip freeze > requirements.txt
echo ".venv/" >> .gitignore

# Développement quotidien
cd mon-projet
source .venv/bin/activate    # ← ne jamais oublier cette étape !
# ... coder, tester ...
deactivate

# Partager avec un collègue
# → il clone le repo et lance :
python -m venv .venv
source .venv/bin/activate
pip install -r requirements.txt
```

---

## 2.1.6 VS Code et les environnements virtuels

VS Code détecte automatiquement les environnements virtuels dans le dossier du projet.

### Configuration dans VS Code

1. Ouvre le dossier du projet dans VS Code
2. `Ctrl+Shift+P` → tape "Python: Select Interpreter"
3. Sélectionne l'interpréteur dans `.venv` (il apparaît en premier avec 🌟)
4. En bas à gauche de VS Code, tu vois maintenant :  `.venv` ✅

### Terminal intégré avec l'environnement actif

Quand tu ouvres un terminal dans VS Code (`Ctrl+`` ` ``), il **active automatiquement** l'environnement virtuel du projet. Tu vois `(.venv)` dans l'invite.

### Fichier `.gitignore` recommandé

```text
# Créer .gitignore à la racine du projet
.venv/
__pycache__/
*.pyc
*.pyo
.env
*.log
```

---

## Résumé de la leçon

```{admonition} Ce qu'il faut retenir — Workflow type
:class: tip

```bash
# 1. Créer l'environnement (une fois par projet)
python -m venv .venv

# 2. Activer (à chaque session de travail)
source .venv/bin/activate          # Linux/Mac
.venv\Scripts\Activate.ps1         # Windows PowerShell

# 3. Installer les dépendances
pip install pandas numpy requests

# 4. Sauvegarder
pip freeze > requirements.txt

# 5. Désactiver en fin de travail
deactivate

# 6. Recréer depuis requirements.txt (nouveau poste)
pip install -r requirements.txt
```
```
