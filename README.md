
# TP formation python à Qavaa Innovate
Formateur : Arnaud ADJIMON F. 
Apprenant : Halidou Natti

# 🏦Mini-Banque (portefeuille)

> Application console de simulation bancaire en Python POO
> Projet de formation — Séance 2 : Structuration, Git, API

---

## 📋 Description

**Mini-Banque** est une application console qui simule une banque simple avec :

- 👤 **Gestion de clients** (nom, liste de comptes)
- 💰 **Comptes bancaires** :
  - `Compte` : compte standard avec solde protégé
  - `CompteCourant` : compte avec découvert autorisé
  - `CompteEpargne` : compte avec taux d'intérêt
- 💸 **Opérations** : dépôt, retrait, ajout d'intérêts
- 💱 **Conversion en devises** : affichage des soldes en EUR via API
- 🖥️ **Menu console** interactif avec gestion d'erreurs

Le projet est **structuré en modules**, **versionné avec Git**, et **publié sur GitHub**.

---

## 🎯 Objectifs pédagogiques

Ce projet met en pratique :

- ✅ **POO** : classes, objets, héritage, polymorphisme, composition
- ✅ **Encapsulation** : attributs protégés (`_solde`), `@property`, validation
- ✅ **Structuration** : modules, packages, `if __name__ == "__main__"`
- ✅ **Git** : versionnement local, commits, branches
- ✅ **GitHub** : dépôt distant, `push`, collaboration
- ✅ **API** : requêtes HTTP avec `requests`, parsing JSON
- ✅ **Environnement virtuel** : `venv`, `requirements.txt`

---

## 🗂️ Structure du projet

### Structure cible
```
portefeuille-proj/
│
├── .gitignore
├── README.md
├── requirements.txt
├── main.py                 ← point d'entrée
│
└── portefeuille/           ← package
    ├── __init__.py         ← marque le dossier comme package
    ├── clients.py          ← classe Client
    ├── comptes.py          ← Compte, CompteCourant, CompteEpargne
    ├── menu.py             ← fonction menu()
    └── taux.py             ← API de conversion
    └── virement.py         ← Compte, CompteCourant, CompteEpargne, API de conversion
```

### Diagramme des classes
```
          ┌──────────────┐
          │    Client    │
          ├──────────────┤
          │ nom          │
          │ comptes[]    │
          ├──────────────┤
          │ ajouter()    │
          │ total()      │
          └──────┬───────┘
                 │ contient
                 ▼
          ┌──────────────┐
          │    Compte    │
          ├──────────────┤
          │ titulaire    │
          │ _solde       │
          ├──────────────┤
          │ deposer()    │
          │ retirer()    │
          └──────┬───────┘
                 │ hérité par
        ┌────────┴─────────┐
        ▼                  ▼
┌──────────────┐   ┌──────────────┐
│CompteCourant │   │CompteEpargne │
├──────────────┤   ├──────────────┤
│ decouvert    │   │ taux         │
├──────────────┤   ├──────────────┤
│ retirer()    │   │ ajouter_     │
│ (redéfini)   │   │   interet()  │
└──────────────┘   └──────────────┘
```

### Rôle de chaque fichier

| Fichier | Rôle |
|---|---|
| `main.py` | Point d'entrée — lance `menu()` |
| `portefeuille/clients.py` | Classe `Client` (nom + liste de comptes) |
| `portefeuille/comptes.py` | Classes `Compte`, `CompteCourant`, `CompteEpargne` |
| `portefeuille/menu.py` | Menu console avec toutes les options |
| `portefeuille/taux.py` | Conversion FCFA → EUR via API |
| `portefeuille/virement.py`                       | Vire    le montant entre deux comptes avec de  devise differentes                              |
| `requirements.txt` | Liste des dépendances (`requests`) |
| `.gitignore` | Fichiers à ne pas versionner |

---

## 🚀 Installation

### Prérequis

- **Python 3.13+** 
- **Git** (pour cloner le projet)
- **Connexion Internet** (pour l'API de change)

### Étapes

```bash
# 1. Cloner le dépôt
git clone https://github.com/nattih/portefeuille_proj.git
cd portefeuille_proj

# 2. Créer un environnement virtuel
python -m venv .venv

# 3. Activer le venv
# Windows PowerShell :
.\venv\Scripts\Activate.ps1
# Windows CMD :
.\venv\Scripts\activate.bat
# macOS / Linux :
source venv/bin/activate

# 4. Installer les dépendances
pip install -r requirements.txt

# 5. Lancer l'application
python main.py

# Et vous verrez le menu ainsi dans le terminal comme suit 


# Faites vos tests --MENU: Veuillez choisir le code correspondant---

Solde du client: 1- Voir solde
Compte courant : 2-Déposer  3-Retirer
Compte épargne : 4-Déposer  5-Retirer  6-Ajouter interêt
7- Voir mes soldes en EUR
0- Quitter
Choix :
