# 2.2 Classes et objets

```{admonition} Objectifs de cette leçon
:class: tip
À la fin de cette leçon, tu sauras :
- Définir une classe avec ses attributs et méthodes
- Créer des objets (instances) à partir d'une classe
- Utiliser `__init__` et `self`
- Distinguer attributs d'instance et attributs de classe
- Implémenter les méthodes spéciales (`__str__`, `__repr__`, `__len__`…)
- Encapsuler les données avec des attributs privés et des propriétés
```

---

## 2.2.1 Paradigme orienté objet

La POO organise le code autour d'**objets** qui représentent des entités du monde réel.

```
Monde réel          →       Code Python
────────────────────────────────────────
Un étudiant         →       Objet `etudiant1`
"La classe Étudiant"→       Classe `Etudiant`
prénom, âge, notes  →       Attributs
calculer_moyenne()  →       Méthode
```

### Programmation procédurale vs POO

```python
# ❌ Approche procédurale — données et fonctions séparées
prenom = "Amadou"
notes = [14, 16, 18]

def calculer_moyenne(notes):
    return sum(notes) / len(notes)

# Ça marche, mais si tu as 30 étudiants → tout se mélange vite

# ✅ Approche POO — données et comportements regroupés
class Etudiant:
    def __init__(self, prenom, notes):
        self.prenom = prenom
        self.notes = notes
    
    def calculer_moyenne(self):
        return sum(self.notes) / len(self.notes)

amadou = Etudiant("Amadou", [14, 16, 18])
print(amadou.calculer_moyenne())   # 16.0
```

---

## 2.2.2 Définir une classe avec `class`

```python
class Etudiant:
    """Représente un étudiant du CESAG."""
    pass   # classe vide pour l'instant

# Créer un objet (instance) de la classe
amadou = Etudiant()
fatou = Etudiant()

print(type(amadou))   # <class '__main__.Etudiant'>
print(amadou)         # <__main__.Etudiant object at 0x...>
```

---

## 2.2.3 Le constructeur `__init__` et `self`

`__init__` est la méthode **constructeur** — elle est appelée automatiquement à la création de chaque objet.

`self` représente l'**instance courante** — c'est le moyen pour l'objet de se référencer lui-même.

```python
class Etudiant:
    """Représente un étudiant du CESAG."""
    
    def __init__(self, prenom, nom, filiere, notes=None):
        """
        Constructeur de la classe Etudiant.
        
        Args:
            prenom (str): Prénom de l'étudiant.
            nom (str): Nom de famille.
            filiere (str): Filière d'inscription (ex: 'MIAGE').
            notes (list): Liste de notes (défaut: liste vide).
        """
        self.prenom = prenom         # attribut d'instance
        self.nom = nom
        self.filiere = filiere
        self.notes = notes if notes is not None else []
    
    def ajouter_note(self, note):
        """Ajoute une note à la liste."""
        if 0 <= note <= 20:
            self.notes.append(note)
        else:
            raise ValueError(f"Note {note} invalide (doit être entre 0 et 20)")
    
    def calculer_moyenne(self):
        """Retourne la moyenne des notes."""
        if not self.notes:
            return 0.0
        return sum(self.notes) / len(self.notes)
    
    def est_admis(self):
        """Retourne True si la moyenne est >= 10."""
        return self.calculer_moyenne() >= 10


# Créer des objets
amadou = Etudiant("Amadou", "Diallo", "MIAGE")
fatou = Etudiant("Fatou", "Sow", "TBFA", [16, 18, 15])

# Ajouter des notes
amadou.ajouter_note(14)
amadou.ajouter_note(16)
amadou.ajouter_note(18)

# Accéder aux attributs
print(amadou.prenom)         # Amadou
print(amadou.filiere)        # MIAGE
print(amadou.notes)          # [14, 16, 18]

# Appeler des méthodes
print(amadou.calculer_moyenne())   # 16.0
print(fatou.calculer_moyenne())    # 16.33...
print(amadou.est_admis())          # True

# Modifier un attribut directement
amadou.filiere = "MIAGE L1"
print(amadou.filiere)   # MIAGE L1
```

```{admonition} Le rôle de `self`
:class: note
`self` est le **premier paramètre** de toutes les méthodes d'instance. Python le passe automatiquement lors de l'appel.

```python
amadou.calculer_moyenne()
# Équivaut exactement à :
Etudiant.calculer_moyenne(amadou)
```
`self` est juste une convention de nom — techniquement tu pourrais écrire `moi`, `this`…  mais ne le fais jamais, c'est une règle universelle en Python.
```

---

## 2.2.4 Attributs d'instance et attributs de classe

```python
class Etudiant:
    # Attribut de CLASSE — partagé par toutes les instances
    etablissement = "CESAG"
    annee_academique = "2025-2026"
    nombre_inscrits = 0   # compteur d'étudiants créés
    
    def __init__(self, prenom, nom, filiere):
        # Attributs d'INSTANCE — propres à chaque objet
        self.prenom = prenom
        self.nom = nom
        self.filiere = filiere
        self.notes = []
        
        # Modifier l'attribut de classe via la classe (pas self)
        Etudiant.nombre_inscrits += 1
    
    def presentation(self):
        return (f"{self.prenom} {self.nom} | {self.filiere} | "
                f"{Etudiant.etablissement} {Etudiant.annee_academique}")


# Créer des objets
amadou = Etudiant("Amadou", "Diallo", "MIAGE")
fatou = Etudiant("Fatou", "Sow", "TBFA")
omar = Etudiant("Omar", "Ba", "MBA")

# Accès à l'attribut de classe
print(Etudiant.etablissement)     # CESAG (via la classe)
print(amadou.etablissement)       # CESAG (via une instance)
print(Etudiant.nombre_inscrits)   # 3

print(amadou.presentation())
# Amadou Diallo | MIAGE | CESAG 2025-2026
```

### Méthodes de classe et méthodes statiques

```python
class Etudiant:
    etablissement = "CESAG"
    
    def __init__(self, prenom, note):
        self.prenom = prenom
        self.note = note
    
    # Méthode d'instance — accès à self
    def est_admis(self):
        return self.note >= 10
    
    # Méthode de classe — accès à cls (la classe elle-même)
    @classmethod
    def depuis_dict(cls, donnees):
        """Crée un Etudiant depuis un dictionnaire."""
        return cls(donnees["prenom"], donnees["note"])
    
    # Méthode statique — ni self ni cls
    @staticmethod
    def valider_note(note):
        """Valide une note (0-20). Pas besoin d'une instance."""
        return 0 <= note <= 20


# Méthode de classe — create depuis dict
data = {"prenom": "Ibrahima", "note": 15.5}
ibrahima = Etudiant.depuis_dict(data)
print(ibrahima.prenom)    # Ibrahima

# Méthode statique — utilisation sans instance
print(Etudiant.valider_note(18))   # True
print(Etudiant.valider_note(25))   # False
```

---

## 2.2.5 Les méthodes spéciales (dunder methods)

Les méthodes avec double underscore (`__nom__`) donnent à tes objets des comportements naturels.

```python
class Etudiant:
    def __init__(self, prenom, nom, note):
        self.prenom = prenom
        self.nom = nom
        self.note = note
        self.notes_detaillees = []
    
    def __str__(self):
        """Appelée par print() et str() — pour les humains."""
        return f"Étudiant : {self.prenom} {self.nom} ({self.note:.1f}/20)"
    
    def __repr__(self):
        """Appelée dans le REPL et pour le débogage — pour les développeurs."""
        return f"Etudiant(prenom={self.prenom!r}, nom={self.nom!r}, note={self.note})"
    
    def __len__(self):
        """Appelée par len() — nombre de notes détaillées."""
        return len(self.notes_detaillees)
    
    def __eq__(self, autre):
        """Appelée par == — deux étudiants sont égaux si même nom."""
        if not isinstance(autre, Etudiant):
            return False
        return self.prenom == autre.prenom and self.nom == autre.nom
    
    def __lt__(self, autre):
        """Appelée par < — comparaison par note (pour le tri)."""
        return self.note < autre.note
    
    def __add__(self, autre):
        """Appelée par + — moyenne de deux étudiants."""
        return (self.note + autre.note) / 2


# Tester les méthodes spéciales
amadou = Etudiant("Amadou", "Diallo", 15.5)
fatou = Etudiant("Fatou", "Sow", 18.0)

print(amadou)           # Étudiant : Amadou Diallo (15.5/20)
print(repr(amadou))     # Etudiant(prenom='Amadou', nom='Diallo', note=15.5)
print(amadou == fatou)  # False
print(amadou < fatou)   # True  (15.5 < 18.0)

# Trier une liste d'étudiants
etudiants = [amadou, fatou, Etudiant("Omar", "Ba", 12.0)]
tries = sorted(etudiants, reverse=True)   # du meilleur au moins bon
for e in tries:
    print(e)
```

---

## 2.2.6 Encapsulation — attributs privés et propriétés

L'encapsulation protège les données internes d'une classe.

```python
class CompteBancaire:
    def __init__(self, titulaire, solde_initial=0):
        self.titulaire = titulaire
        self.__solde = solde_initial   # __ → attribut PRIVÉ (convention Python)
    
    # Property — accès en lecture
    @property
    def solde(self):
        """Retourne le solde (lecture seule)."""
        return self.__solde
    
    # Setter — accès en écriture avec validation
    @solde.setter
    def solde(self, montant):
        if montant < 0:
            raise ValueError("Le solde ne peut pas être négatif")
        self.__solde = montant
    
    def deposer(self, montant):
        if montant <= 0:
            raise ValueError("Le montant doit être positif")
        self.__solde += montant
        print(f"✅ Dépôt de {montant} FCFA. Nouveau solde : {self.__solde} FCFA")
    
    def retirer(self, montant):
        if montant > self.__solde:
            raise ValueError("Solde insuffisant")
        self.__solde -= montant
        print(f"✅ Retrait de {montant} FCFA. Nouveau solde : {self.__solde} FCFA")
    
    def __str__(self):
        return f"Compte de {self.titulaire} : {self.__solde} FCFA"


compte = CompteBancaire("Amadou Diallo", 50000)
compte.deposer(10000)
compte.retirer(5000)
print(compte)              # Compte de Amadou Diallo : 55000 FCFA
print(compte.solde)        # 55000  ← accès via la property

# ❌ Accès direct impossible (attribut privé)
# print(compte.__solde)   # AttributeError
```

---

## Résumé de la leçon

```{admonition} Ce qu'il faut retenir
:class: tip

```python
class MaClasse:
    attribut_classe = "valeur"   # partagé par toutes les instances
    
    def __init__(self, param1, param2):   # constructeur
        self.attribut = param1    # attribut d'instance
        self.__prive = param2     # attribut privé (convention)
    
    def methode(self):            # méthode d'instance
        return self.attribut
    
    @classmethod
    def methode_classe(cls):      # accès à la classe
        pass
    
    @staticmethod
    def methode_statique():       # ni self ni cls
        pass
    
    @property
    def prive(self):              # getter
        return self.__prive
    
    @prive.setter
    def prive(self, valeur):      # setter avec validation
        self.__prive = valeur
    
    def __str__(self):            # pour print()
        return f"MaClasse({self.attribut})"
    
    def __repr__(self):           # pour le débogage
        return f"MaClasse(param1={self.attribut!r})"

# Créer une instance
objet = MaClasse("valeur1", "valeur2")
print(objet)           # → appelle __str__
print(objet.methode()) # → appelle methode()
```
```

---

## TP 9 — Système de gestion des étudiants CESAG

```{admonition} Exercice à faire en TD (1h)
:class: warning

### Objectif
Créer un système complet de gestion des étudiants en utilisant la POO.

### Consignes

Crée `systeme_cesag.py` avec les classes suivantes :

**1. Classe `Note` (4 pts)**
```python
class Note:
    def __init__(self, matiere, valeur, coefficient):
        # matiere : str, valeur : float (0-20), coefficient : int
        pass
    
    def points(self):
        """Retourne valeur × coefficient."""
        pass
    
    def __str__(self):
        pass
```

**2. Classe `Etudiant` (8 pts)**
```python
class Etudiant:
    def __init__(self, matricule, prenom, nom, filiere):
        # notes : liste d'objets Note
        pass
    
    def ajouter_note(self, note_obj):
        """Ajoute un objet Note avec validation."""
        pass
    
    def moyenne_ponderee(self):
        """Calcule la moyenne pondérée."""
        pass
    
    def mention(self):
        """Retourne la mention selon la moyenne."""
        pass
    
    def est_admis(self):
        """True si moyenne >= 10 et aucune note < 5."""
        pass
    
    def bulletin(self):
        """Affiche le bulletin complet formaté."""
        pass
    
    def __str__(self):
        pass
    
    def __lt__(self, autre):
        """Pour le tri par moyenne."""
        pass
```

**3. Classe `Promotion` (8 pts)**
```python
class Promotion:
    def __init__(self, nom, annee):
        # nom : str (ex: "L1 MIAGE"), annee : str (ex: "2025-2026")
        # etudiants : liste d'objets Etudiant
        pass
    
    def ajouter_etudiant(self, etudiant):
        pass
    
    def trouver_etudiant(self, matricule):
        """Retourne l'Etudiant avec ce matricule ou None."""
        pass
    
    def classement(self):
        """Retourne la liste triée par moyenne décroissante."""
        pass
    
    def statistiques(self):
        """Affiche : nb étudiants, moyenne promo, % admis, meilleur, moins bon."""
        pass
    
    def afficher_classement(self):
        """Affiche le podium (top 3) et le classement complet."""
        pass
```

**4. Programme principal**
- Crée une promotion "L1 MIAGE 2025-2026" avec 5 étudiants
- Ajoute des notes pour 5 matières (Maths coef 4, Info coef 4, Gestion coef 3, Anglais coef 2, Sport coef 1)
- Affiche les bulletins individuels
- Affiche les statistiques et le classement de la promotion
```
