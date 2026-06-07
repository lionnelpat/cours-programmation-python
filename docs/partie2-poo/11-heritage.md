# 2.3 Héritage et polymorphisme

```{admonition} Objectifs de cette leçon
:class: tip
À la fin de cette leçon, tu sauras :
- Créer une hiérarchie de classes avec l'héritage
- Redéfinir (override) des méthodes dans les sous-classes
- Utiliser `super()` pour appeler la classe parente
- Comprendre et appliquer le polymorphisme
- Utiliser `isinstance()` et `issubclass()`
- Créer des classes abstraites avec `abc`
```

---

## 2.3.1 Le principe d'héritage

L'héritage permet à une **classe enfant** (sous-classe) d'**hériter** des attributs et méthodes d'une **classe parente** (super-classe), puis de les étendre ou les modifier.

```
               PersonnelCESAG
              /               \
        Enseignant          Personnel administratif
        /      \
  Professeur  Vacataire
```

**Avantages :**
- **Réutilisation** du code — on n'écrit pas deux fois la même chose
- **Organisation** hiérarchique naturelle
- **Extensibilité** — facile d'ajouter de nouveaux types

---

## 2.3.2 Syntaxe de l'héritage en Python

```python
# Classe parente (base)
class Personne:
    def __init__(self, prenom, nom, age):
        self.prenom = prenom
        self.nom = nom
        self.age = age
    
    def presentation(self):
        return f"{self.prenom} {self.nom}, {self.age} ans"
    
    def __str__(self):
        return f"{self.prenom} {self.nom}"


# Classe enfant — hérite de Personne
class Etudiant(Personne):   # ← Personne entre parenthèses = héritage
    def __init__(self, prenom, nom, age, filiere, matricule):
        # Appel du constructeur parent pour initialiser prenom, nom, age
        super().__init__(prenom, nom, age)
        # Attributs spécifiques à Etudiant
        self.filiere = filiere
        self.matricule = matricule
        self.notes = []
    
    def ajouter_note(self, note):
        self.notes.append(note)
    
    def moyenne(self):
        return sum(self.notes) / len(self.notes) if self.notes else 0.0
    
    # Override de presentation() — redéfinit le comportement parent
    def presentation(self):
        base = super().presentation()   # appelle la méthode du parent
        return f"{base} | {self.filiere} | Matricule : {self.matricule}"


# Autre classe enfant
class Enseignant(Personne):
    def __init__(self, prenom, nom, age, specialite, grade):
        super().__init__(prenom, nom, age)
        self.specialite = specialite
        self.grade = grade
        self.cours = []
    
    def assigner_cours(self, cours):
        self.cours.append(cours)
    
    def presentation(self):
        base = super().presentation()
        return f"{base} | {self.grade} en {self.specialite}"


# Utilisation
amadou = Etudiant("Amadou", "Diallo", 21, "L1 MIAGE", "CES001")
amadou.ajouter_note(16)
amadou.ajouter_note(18)

prof_fall = Enseignant("Cheikh", "Fall", 45, "Informatique", "Maître de conférences")

# L'étudiant a accès aux méthodes héritées ET ses propres méthodes
print(amadou.presentation())    # Amadou Diallo, 21 ans | L1 MIAGE | Matricule : CES001
print(prof_fall.presentation()) # Cheikh Fall, 45 ans | Maître de conférences en Informatique

# Vérification d'héritage
print(isinstance(amadou, Etudiant))   # True
print(isinstance(amadou, Personne))   # True ← un Etudiant EST AUSSI une Personne
print(isinstance(amadou, Enseignant)) # False
print(issubclass(Etudiant, Personne)) # True
```

---

## 2.3.3 Redéfinir (override) une méthode

```python
class Personne:
    def saluer(self):
        return "Bonjour, je suis une personne."

class Etudiant(Personne):
    def saluer(self):
        return "Bonjour, je suis un étudiant du CESAG !"

class Enseignant(Personne):
    def saluer(self):
        return "Bonjour, je suis un enseignant du CESAG."

# Chaque classe a son propre comportement pour saluer()
p = Personne()
e = Etudiant()
n = Enseignant()

print(p.saluer())   # Bonjour, je suis une personne.
print(e.saluer())   # Bonjour, je suis un étudiant du CESAG !
print(n.saluer())   # Bonjour, je suis un enseignant du CESAG.
```

---

## 2.3.4 La fonction `super()`

`super()` donne accès aux méthodes de la classe **parente directe**.

```python
class Animal:
    def __init__(self, nom, espece):
        self.nom = nom
        self.espece = espece
        print(f"  Animal.__init__ → {nom} ({espece})")
    
    def decrire(self):
        return f"{self.nom} est un {self.espece}"


class Chien(Animal):
    def __init__(self, nom, race):
        print(f"  Chien.__init__ → {nom} ({race})")
        super().__init__(nom, "chien")   # appelle Animal.__init__
        self.race = race
    
    def decrire(self):
        base = super().decrire()   # appelle Animal.decrire()
        return f"{base} de race {self.race}"


rex = Chien("Rex", "Berger allemand")
# Chien.__init__ → Rex (Berger allemand)
# Animal.__init__ → Rex (chien)

print(rex.decrire())
# Rex est un chien de race Berger allemand
```

---

## 2.3.5 Héritage multiple

Python supporte l'héritage depuis **plusieurs classes parentes**.

```python
class Administrateur:
    def __init__(self, matricule_admin):
        self.matricule_admin = matricule_admin
    
    def acceder_admin(self):
        return f"Accès admin : {self.matricule_admin}"

class Enseignant:
    def __init__(self, specialite):
        self.specialite = specialite
    
    def enseigner(self):
        return f"Cours de {self.specialite}"

# Héritage multiple
class DirecteurPedagogique(Enseignant, Administrateur):
    def __init__(self, prenom, nom, specialite, matricule):
        Enseignant.__init__(self, specialite)
        Administrateur.__init__(self, matricule)
        self.prenom = prenom
        self.nom = nom
    
    def presentation(self):
        return f"Dr. {self.prenom} {self.nom} — {self.specialite}"


directeur = DirecteurPedagogique("Mamadou", "Ndiaye", "Informatique", "ADM001")
print(directeur.presentation())   # Dr. Mamadou Ndiaye — Informatique
print(directeur.enseigner())      # Cours de Informatique
print(directeur.acceder_admin())  # Accès admin : ADM001
```

---

## 2.3.6 Polymorphisme

Le polymorphisme signifie qu'un **même appel de méthode** produit des comportements différents selon le **type réel** de l'objet.

```python
class Evaluation:
    def __init__(self, titre):
        self.titre = titre
    
    def noter(self, etudiant):
        """Méthode générique — à redéfinir dans les sous-classes."""
        raise NotImplementedError("Chaque type d'évaluation doit implémenter noter()")
    
    def __str__(self):
        return self.titre


class Examen(Evaluation):
    def __init__(self, titre, duree_heures):
        super().__init__(titre)
        self.duree = duree_heures
    
    def noter(self, etudiant):
        return f"{etudiant} : examen écrit de {self.duree}h → note /20"


class TP(Evaluation):
    def __init__(self, titre, langage):
        super().__init__(titre)
        self.langage = langage
    
    def noter(self, etudiant):
        return f"{etudiant} : TP pratique en {self.langage} → note /20"


class ProjetGroupe(Evaluation):
    def __init__(self, titre, nb_membres_max):
        super().__init__(titre)
        self.nb_membres_max = nb_membres_max
    
    def noter(self, etudiant):
        return f"{etudiant} : projet groupe (max {self.nb_membres_max}) → note /20"


# Polymorphisme en action — même interface, comportements différents
evaluations = [
    Examen("Partiel Maths", 3),
    TP("TP Python", "Python"),
    ProjetGroupe("Projet Web", 3),
    Examen("Examen Final Info", 2),
]

etudiant = "Amadou Diallo"

# On appelle noter() sur chaque évaluation → comportement différent automatiquement
print(f"\n--- Évaluations de {etudiant} ---")
for eval in evaluations:
    print(f"  {eval}: {eval.noter(etudiant)}")
```

---

## 2.3.7 `isinstance()` et `issubclass()`

```python
class PersonnelCESAG:
    pass

class Etudiant(PersonnelCESAG):
    pass

class Enseignant(PersonnelCESAG):
    pass

class ProfesseurAssocie(Enseignant):
    pass

amadou = Etudiant()
dr_fall = ProfesseurAssocie()

# isinstance(objet, Classe) — est-ce que l'objet est de ce type (ou sous-type) ?
print(isinstance(amadou, Etudiant))        # True
print(isinstance(amadou, PersonnelCESAG))  # True
print(isinstance(amadou, Enseignant))      # False

print(isinstance(dr_fall, ProfesseurAssocie)) # True
print(isinstance(dr_fall, Enseignant))        # True  ← héritage
print(isinstance(dr_fall, PersonnelCESAG))    # True  ← héritage transitif

# issubclass(SousClasse, SuperClasse) — relation entre classes
print(issubclass(Etudiant, PersonnelCESAG))      # True
print(issubclass(ProfesseurAssocie, Enseignant))  # True
print(issubclass(Etudiant, Enseignant))            # False

# Utilisation pratique
def afficher_info(personne):
    if isinstance(personne, Etudiant):
        print(f"Étudiant détecté")
    elif isinstance(personne, Enseignant):
        print(f"Enseignant détecté")
    else:
        print(f"Type inconnu : {type(personne).__name__}")
```

---

## 2.3.8 Classes abstraites avec `abc`

Une **classe abstraite** définit une interface (méthodes obligatoires) sans les implémenter — elle ne peut pas être instanciée directement.

```python
from abc import ABC, abstractmethod

class PersonnelCESAG(ABC):   # ABC = Abstract Base Class
    def __init__(self, prenom, nom, matricule):
        self.prenom = prenom
        self.nom = nom
        self.matricule = matricule
    
    @abstractmethod   # ← méthode obligatoire dans chaque sous-classe
    def calculer_remuneration(self):
        """Chaque type de personnel a sa propre logique de rémunération."""
        pass
    
    @abstractmethod
    def get_role(self):
        """Retourne le rôle dans l'institution."""
        pass
    
    # Méthode concrète (non abstraite) — héritée directement
    def presentation(self):
        return f"{self.get_role()} : {self.prenom} {self.nom} [{self.matricule}]"
    
    def __str__(self):
        return self.presentation()


class EnseignantPermanent(PersonnelCESAG):
    def __init__(self, prenom, nom, matricule, salaire_base, nb_heures):
        super().__init__(prenom, nom, matricule)
        self.salaire_base = salaire_base
        self.nb_heures = nb_heures
    
    def calculer_remuneration(self):
        return self.salaire_base + (self.nb_heures * 5000)
    
    def get_role(self):
        return "Enseignant Permanent"


class Vacataire(PersonnelCESAG):
    def __init__(self, prenom, nom, matricule, taux_horaire, nb_heures):
        super().__init__(prenom, nom, matricule)
        self.taux_horaire = taux_horaire
        self.nb_heures = nb_heures
    
    def calculer_remuneration(self):
        return self.taux_horaire * self.nb_heures
    
    def get_role(self):
        return "Vacataire"


# ❌ Impossible d'instancier une classe abstraite
# p = PersonnelCESAG("X", "Y", "Z")   # TypeError !

# ✅ Instancier les sous-classes concrètes
dr_fall = EnseignantPermanent("Cheikh", "Fall", "ENS001", 800000, 60)
m_ba = Vacataire("Ibrahima", "Ba", "VAC001", 15000, 40)

personnel = [dr_fall, m_ba]

for p in personnel:
    print(p)
    print(f"  Rémunération : {p.calculer_remuneration():,} FCFA\n")
```

---

## Résumé de la leçon

```{admonition} Ce qu'il faut retenir
:class: tip

```python
# Héritage
class Enfant(Parent):
    def __init__(self, param_enfant, param_parent):
        super().__init__(param_parent)   # initialiser le parent
        self.attribut_enfant = param_enfant
    
    def methode_override(self):    # redéfinir une méthode parent
        base = super().methode_override()   # appel optionnel au parent
        return f"{base} + ajout enfant"

# Polymorphisme
for objet in liste_objets_differents:
    objet.methode_commune()   # comportement selon le type réel

# Vérifications
isinstance(objet, Classe)           # objet est-il de ce type ?
issubclass(SousClasse, SuperClasse) # relation entre classes ?

# Classe abstraite
from abc import ABC, abstractmethod
class Abstract(ABC):
    @abstractmethod
    def methode_obligatoire(self):
        pass
```
```

---

## TP 10 — Hiérarchie de personnels CESAG

```{admonition} Exercice à faire en TD (1h)
:class: warning

### Objectif
Modéliser la hiérarchie complète du personnel du CESAG avec l'héritage.

### Consignes

**1. Classe abstraite `PersonnelCESAG` (5 pts)**
Attributs : matricule, prenom, nom, date_embauche
Méthodes abstraites : `calculer_salaire()`, `get_type()`
Méthodes concrètes : `anciennete()` (années depuis embauche), `__str__()`

**2. Classe `EnseignantPermanent(PersonnelCESAG)` (5 pts)**
Attributs supplémentaires : specialite, grade (Assistant, Maître de conf., Professeur), salaire_base, heures_supplementaires
`calculer_salaire()` = salaire_base + (heures_supp × 8 000 FCFA)
Prime d'ancienneté : +2% par an d'ancienneté

**3. Classe `Vacataire(PersonnelCESAG)` (5 pts)**
Attributs : taux_horaire, nb_heures_mois
`calculer_salaire()` = taux_horaire × nb_heures_mois
Pas de prime d'ancienneté

**4. Classe `PersonnelAdministratif(PersonnelCESAG)` (5 pts)**
Attributs : poste, salaire_mensuel, prime_rendement (%)
`calculer_salaire()` = salaire_mensuel × (1 + prime_rendement/100)

**5. Classe `RHManager` (gestionnaire) (5 pts)**
```python
class RHManager:
    def __init__(self):
        self.personnel = []
    
    def recruter(self, personne):
        pass
    
    def masse_salariale(self):
        """Total des salaires du mois."""
        pass
    
    def rapport_mensuel(self):
        """Affiche un rapport complet : liste par type, masse salariale."""
        pass
    
    def trouver(self, matricule):
        pass
```

**Programme principal** : créer 8 membres du personnel (3 enseignants, 2 vacataires, 3 admin), afficher le rapport mensuel.
```
