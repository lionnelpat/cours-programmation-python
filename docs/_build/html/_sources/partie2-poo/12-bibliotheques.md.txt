# 2.4 Bibliothèques tierces — pandas

```{admonition} Objectifs de cette leçon
:class: tip
À la fin de cette leçon, tu sauras :
- Installer pandas dans un environnement virtuel
- Créer et manipuler des DataFrames
- Explorer, filtrer et trier des données
- Calculer des statistiques descriptives
- Grouper et agréger des données
- Lire et écrire des fichiers CSV et Excel
```

---

## 2.4.1 Installer pandas

```bash
# Dans ton environnement virtuel activé
source .venv/bin/activate    # ou .venv\Scripts\activate sur Windows

pip install pandas
pip install openpyxl   # pour lire/écrire des fichiers Excel

# Vérifier l'installation
python -c "import pandas as pd; print(pd.__version__)"
```

---

## 2.4.2 Le DataFrame — la structure centrale de pandas

Un **DataFrame** est un tableau de données **bidimensionnel** — comme une feuille Excel en Python.

```
         prenom      filiere   note_maths  note_info  note_gestion
0        Amadou       MIAGE        16.0       18.0        14.0
1         Fatou        TBFA        14.5       15.0        17.0
2          Omar        MIAGE        12.0       16.0        13.5
3     Aïssatou        MIAGE        18.0       19.0        16.0
4      Ibrahima         MBA        11.0       13.0        15.0
  ↑ index               ↑ colonnes              ↑ valeurs
```

**Concepts de base :**
- **Lignes** (rows) = une observation / un enregistrement
- **Colonnes** (columns) = une variable / un attribut
- **Index** = identifiant de chaque ligne (0, 1, 2… ou personnalisé)
- **Series** = une seule colonne du DataFrame

---

## 2.4.3 Créer un DataFrame

```python
import pandas as pd

# ── Depuis un dictionnaire ────────────────────────────────────────────────
donnees = {
    "prenom":       ["Amadou", "Fatou", "Omar", "Aïssatou", "Ibrahima"],
    "nom":          ["Diallo", "Sow", "Ba", "Ndoye", "Fall"],
    "filiere":      ["MIAGE", "TBFA", "MIAGE", "MIAGE", "MBA"],
    "note_maths":   [16.0, 14.5, 12.0, 18.0, 11.0],
    "note_info":    [18.0, 15.0, 16.0, 19.0, 13.0],
    "note_gestion": [14.0, 17.0, 13.5, 16.0, 15.0],
}

df = pd.DataFrame(donnees)
print(df)
print(type(df))   # <class 'pandas.core.frame.DataFrame'>

# ── Depuis une liste de dictionnaires ─────────────────────────────────────
etudiants = [
    {"matricule": "CES001", "prenom": "Amadou", "note": 16.5},
    {"matricule": "CES002", "prenom": "Fatou",  "note": 18.0},
    {"matricule": "CES003", "prenom": "Omar",   "note": 12.5},
]
df2 = pd.DataFrame(etudiants)
print(df2)

# Index personnalisé
df2 = pd.DataFrame(etudiants, index=["CES001", "CES002", "CES003"])
# ou
df_matricule = pd.DataFrame(etudiants).set_index("matricule")
print(df_matricule)
```

---

## 2.4.4 Explorer les données

```python
import pandas as pd

df = pd.read_csv("etudiants_cesag.csv", encoding="utf-8")

# Aperçu rapide
print(df.head(5))     # 5 premières lignes
print(df.tail(3))     # 3 dernières lignes
print(df.sample(3))   # 3 lignes aléatoires

# Structure du DataFrame
print(df.shape)       # (nb_lignes, nb_colonnes) → (25, 7)
print(df.columns)     # Index(['prenom', 'nom', 'filiere', 'note_maths', ...])
print(df.dtypes)      # types de chaque colonne
print(df.info())      # résumé complet (types + valeurs manquantes)

# Statistiques descriptives
print(df.describe())  # count, mean, std, min, 25%, 50%, 75%, max
print(df["note_maths"].describe())  # pour une seule colonne

# Valeurs manquantes
print(df.isnull().sum())   # nombre de NaN par colonne
print(df.isnull().any())   # True si au moins un NaN dans la colonne
```

---

## 2.4.5 Sélection de colonnes et de lignes

```python
import pandas as pd

# ── Sélection de colonnes ─────────────────────────────────────────────────
# Une colonne → Series (une dimension)
prenoms = df["prenom"]
print(type(prenoms))   # <class 'pandas.core.series.Series'>

# Plusieurs colonnes → DataFrame (deux dimensions)
identite = df[["prenom", "nom", "filiere"]]   # double crochet !
notes = df[["note_maths", "note_info", "note_gestion"]]

# ── Sélection de lignes ───────────────────────────────────────────────────
# Par index (position)
print(df.iloc[0])     # première ligne (index position 0)
print(df.iloc[0:3])   # lignes 0, 1, 2
print(df.iloc[-1])    # dernière ligne

# Par label (nom d'index)
print(df.loc["CES001"])     # si l'index est le matricule

# Sélection ligne + colonne
print(df.iloc[0, 2])           # ligne 0, colonne 2
print(df.iloc[0:3, 1:4])       # sous-tableau (lignes 0-2, colonnes 1-3)
print(df.loc["CES001", "note_maths"])  # par nom

# ── Nouvelle colonne calculée ─────────────────────────────────────────────
df["moyenne"] = (df["note_maths"] + df["note_info"] + df["note_gestion"]) / 3
df["moyenne"] = df["moyenne"].round(2)

# Ou avec apply() pour une logique plus complexe
def calculer_mention(note):
    if note >= 16: return "Bien"
    elif note >= 14: return "Assez Bien"
    elif note >= 10: return "Passable"
    else: return "Insuffisant"

df["mention"] = df["moyenne"].apply(calculer_mention)

print(df[["prenom", "moyenne", "mention"]].head(10))
```

---

## 2.4.6 Filtrer les données

```python
# ── Filtres simples ───────────────────────────────────────────────────────
# Étudiants MIAGE
miage = df[df["filiere"] == "MIAGE"]
print(f"Étudiants MIAGE : {len(miage)}")

# Étudiants avec moyenne >= 14
bons_etudiants = df[df["moyenne"] >= 14]

# Combinaison de filtres
miage_admis = df[(df["filiere"] == "MIAGE") & (df["moyenne"] >= 10)]
# ⚠️ Utiliser & (et), | (ou), ~ (non) — PAS and, or, not

tres_bons = df[(df["moyenne"] >= 16) | (df["note_info"] == 20)]
non_admis = df[~(df["moyenne"] >= 10)]   # ~ = NOT

# ── isin() — appartenance à une liste ────────────────────────────────────
filieres_tech = df[df["filiere"].isin(["MIAGE", "DTS"])]

# ── between() — intervalle ────────────────────────────────────────────────
bonne_note = df[df["moyenne"].between(14, 18, inclusive="both")]

# ── str — filtres texte ───────────────────────────────────────────────────
# Prenoms commençant par 'A'
prenom_a = df[df["prenom"].str.startswith("A")]
# Contient une chaîne (insensible à la casse)
dakar = df[df["ville"].str.contains("Dakar", case=False, na=False)]

print(bons_etudiants[["prenom", "filiere", "moyenne"]].to_string())
```

---

## 2.4.7 Trier, grouper et agréger

```python
# ── Trier ─────────────────────────────────────────────────────────────────
# Par moyenne décroissante
classement = df.sort_values("moyenne", ascending=False)
print("Classement :")
print(classement[["prenom", "filiere", "moyenne"]].head(5))

# Plusieurs critères
df_trie = df.sort_values(["filiere", "moyenne"], ascending=[True, False])

# ── groupby() — agréger par groupe ───────────────────────────────────────
# Moyenne par filière
stats_filieres = df.groupby("filiere")["moyenne"].mean()
print("\nMoyenne par filière :")
print(stats_filieres.round(2))

# Plusieurs statistiques à la fois
stats_completes = df.groupby("filiere")["moyenne"].agg(
    moyenne_promo="mean",
    note_max="max",
    note_min="min",
    nb_etudiants="count",
    nb_admis=lambda x: (x >= 10).sum()
)
print(stats_completes.round(2))

# Grouper sur plusieurs colonnes
par_filiere_mention = df.groupby(["filiere", "mention"]).size()
print("\nDistribution des mentions par filière :")
print(par_filiere_mention)

# Compter les valeurs uniques
print("\nDistribution des filières :")
print(df["filiere"].value_counts())

# ── Pivots ────────────────────────────────────────────────────────────────
pivot = df.pivot_table(
    values="moyenne",
    index="filiere",
    columns="mention",
    aggfunc="count",
    fill_value=0
)
print("\nTableau croisé filière × mention :")
print(pivot)
```

---

## 2.4.8 Lire et écrire des fichiers CSV et Excel

### Lire des fichiers

```python
import pandas as pd

# ── CSV ───────────────────────────────────────────────────────────────────
# Cas simple
df = pd.read_csv("etudiants.csv")

# Avec options
df = pd.read_csv(
    "etudiants.csv",
    encoding="utf-8",         # encodage (utf-8, latin-1...)
    sep=";",                  # séparateur (virgule par défaut)
    decimal=",",              # virgule décimale française
    index_col="matricule",    # colonne à utiliser comme index
    na_values=["N/A", "-"],   # valeurs à interpréter comme NaN
)

# ── Excel ─────────────────────────────────────────────────────────────────
df_excel = pd.read_excel(
    "etudiants.xlsx",
    sheet_name="Promotion2025",   # nom de la feuille
    header=0,                     # ligne d'en-tête (0 = première)
)

# Lire plusieurs feuilles
feuilles = pd.read_excel("classeur.xlsx", sheet_name=None)  # dict de DataFrames
for nom, feuille in feuilles.items():
    print(f"Feuille '{nom}' : {len(feuille)} lignes")
```

### Écrire des fichiers

```python
# ── CSV ───────────────────────────────────────────────────────────────────
df.to_csv("resultats.csv", index=False, encoding="utf-8")
# index=False → ne pas écrire l'index dans le fichier

# CSV français (point-virgule, virgule décimale)
df.to_csv("resultats_fr.csv", sep=";", decimal=",", index=False, encoding="utf-8-sig")
# utf-8-sig → BOM pour que Excel l'ouvre correctement

# ── Excel ─────────────────────────────────────────────────────────────────
df.to_excel("resultats.xlsx", sheet_name="Notes", index=False)

# Plusieurs feuilles dans un fichier Excel
with pd.ExcelWriter("rapport_complet.xlsx") as writer:
    df.to_excel(writer, sheet_name="Toutes les notes", index=False)
    classement.to_excel(writer, sheet_name="Classement", index=False)
    stats_filieres.to_excel(writer, sheet_name="Stats filières")
    
print("✅ Fichier Excel créé !")
```

---

## Exemple complet — Analyse de la promotion CESAG

```python
import pandas as pd
import os

# Données simulées pour l'exemple
donnees = {
    "matricule":  ["CES001","CES002","CES003","CES004","CES005",
                   "CES006","CES007","CES008","CES009","CES010"],
    "prenom":     ["Amadou","Fatou","Omar","Aïssatou","Ibrahima",
                   "Moussa","Mariama","Cheikh","Rokhaya","Abdou"],
    "filiere":    ["MIAGE","TBFA","MIAGE","MIAGE","MBA",
                   "TBFA","MIAGE","MBA","TBFA","MIAGE"],
    "maths":      [16.0,14.5,12.0,18.0,11.0,9.0,17.5,13.0,15.0,8.5],
    "info":       [18.0,15.0,16.0,19.0,13.0,11.0,18.5,14.0,12.0,10.0],
    "gestion":    [14.0,17.0,13.5,16.0,15.0,13.0,15.5,16.0,14.0,12.0],
    "anglais":    [12.0,16.0,10.0,15.0,17.0,12.0,14.0,18.0,11.0,9.0],
}

df = pd.DataFrame(donnees)

# Calcul de la moyenne pondérée : maths(4), info(4), gestion(3), anglais(2)
df["moyenne"] = (
    df["maths"]   * 4 +
    df["info"]    * 4 +
    df["gestion"] * 3 +
    df["anglais"] * 2
) / (4 + 4 + 3 + 2)

df["moyenne"] = df["moyenne"].round(2)

# Mention
def mention(note):
    if note >= 16: return "Honorable"
    elif note >= 14: return "Bien"
    elif note >= 12: return "Assez Bien"
    elif note >= 10: return "Passable"
    else: return "Insuffisant"

df["mention"] = df["moyenne"].apply(mention)
df["admis"]   = df["moyenne"] >= 10

# ── Affichage du classement ───────────────────────────────────────────────
classement = df[["prenom","filiere","moyenne","mention","admis"]].sort_values(
    "moyenne", ascending=False
).reset_index(drop=True)
classement.index += 1   # rang commence à 1

print("=" * 65)
print("        CLASSEMENT PROMOTION L1 — CESAG 2025-2026")
print("=" * 65)
print(classement.to_string())
print()

# ── Statistiques par filière ──────────────────────────────────────────────
stats = df.groupby("filiere").agg(
    Effectif=("prenom", "count"),
    Moyenne=("moyenne", "mean"),
    Meilleure=("moyenne", "max"),
    Admis=("admis", "sum")
).round(2)

stats["Taux admis %"] = (stats["Admis"] / stats["Effectif"] * 100).round(1)

print("Statistiques par filière :")
print(stats.to_string())
print()

# ── Export ────────────────────────────────────────────────────────────────
os.makedirs("resultats", exist_ok=True)
df.to_csv("resultats/notes_brutes.csv", index=False, encoding="utf-8-sig", sep=";")
classement.to_excel("resultats/classement.xlsx", sheet_name="Classement", index=True)
print("✅ Fichiers exportés dans le dossier 'resultats/'")
```

---

## Résumé de la leçon

```{admonition} Ce qu'il faut retenir
:class: tip

```python
import pandas as pd

# Créer un DataFrame
df = pd.DataFrame(dict_ou_liste)
df = pd.read_csv("fichier.csv", encoding="utf-8")
df = pd.read_excel("fichier.xlsx", sheet_name="Feuille1")

# Explorer
df.head(5), df.tail(3), df.info(), df.describe()
df.shape, df.columns, df.dtypes

# Sélectionner
df["col"]                # une colonne (Series)
df[["c1", "c2"]]        # plusieurs colonnes (DataFrame)
df.iloc[0], df.iloc[0:5]   # par position
df.loc["index_label"]      # par label

# Filtrer
df[df["col"] > valeur]
df[(cond1) & (cond2)]   # ET
df[(cond1) | (cond2)]   # OU

# Trier
df.sort_values("col", ascending=False)

# Grouper et agréger
df.groupby("col")["autre"].mean()
df.groupby("col").agg(moy="mean", max="max")

# Nouvelles colonnes
df["nouvelle"] = df["col1"] + df["col2"]
df["mention"] = df["moyenne"].apply(ma_fonction)

# Exporter
df.to_csv("fichier.csv", index=False)
df.to_excel("fichier.xlsx", sheet_name="Feuille")
```
```

---

## TP Final — Analyse des résultats des étudiants CESAG

```{admonition} Projet de fin de cours — Séance 6 (1h30)
:class: warning

### Objectif
Créer un système d'analyse complet des résultats académiques en combinant la POO et pandas.

### Données

Télécharge ou crée un fichier `etudiants_l1_2025.csv` avec :
- 20 étudiants minimum
- Colonnes : matricule, prenom, nom, filiere, maths, info, gestion, anglais, droit, sport

### Consignes

**1. Chargement et nettoyage (4 pts)**
```python
def charger_et_nettoyer(fichier_csv):
    """
    Charge le CSV, vérifie les valeurs manquantes,
    remplace les NaN par la médiane de la colonne,
    et s'assure que les notes sont bien dans [0, 20].
    """
    pass
```

**2. Enrichissement du DataFrame (4 pts)**
Ajouter les colonnes calculées :
- `moyenne_ponderee` : Maths(4), Info(4), Gestion(3), Anglais(2), Droit(2), Sport(1)
- `mention` : selon la moyenne
- `decision` : "Admis" / "Rattrapage" / "Redoublement"
- `rang` : classement dans la promotion

**3. Analyse par filière (4 pts)**
```python
def rapport_par_filiere(df):
    """
    Retourne un DataFrame avec pour chaque filière :
    effectif, moyenne, max, min, % admis, % rattrapage
    """
    pass
```

**4. Visualisation textuelle (4 pts)**
Afficher :
- Le podium (top 3 toutes filières)
- Le classement complet par filière
- Un histogramme ASCII des moyennes (tranches de 2 points)

**5. Export complet (4 pts)**
Créer un fichier Excel `rapport_l1_2025.xlsx` avec :
- Feuille "Classement" : tous les étudiants triés
- Feuille "Stats filières" : le rapport par filière
- Feuille "Admis" : uniquement les étudiants admis
- Feuille "Rattrapage" : uniquement les étudiants en rattrapage

### Bonus — Intégration POO + pandas
Créer une classe `AnalyseurPromotion` qui encapsule tout le traitement :
```python
class AnalyseurPromotion:
    def __init__(self, fichier_csv):
        self.df = self.charger_et_nettoyer(fichier_csv)
        self.enrichir()
    
    def charger_et_nettoyer(self, fichier): ...
    def enrichir(self): ...
    def rapport_par_filiere(self): ...
    def afficher_podium(self): ...
    def exporter_excel(self, fichier_sortie): ...
    
    def __str__(self):
        return f"Promotion de {len(self.df)} étudiants — {self.df['filiere'].nunique()} filières"
```
```
