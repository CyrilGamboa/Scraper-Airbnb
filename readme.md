# Scraper Airbnb

Un projet Python permettant de **scraper automatiquement des annonces Airbnb** et de générer des fichiers **Excel** exploitables.

## Fonctionnalités
- Scraping automatique des annonces par **commune** et par période.
- Archivage des pages en **HTML** et **JSON**.
- Extraction d’informations (titre, prix, typologie, etc.).
- Export en fichier **Excel (.xlsx)**.
- Gestion des **vacances scolaires** pour couvrir toutes les périodes.

## Arborescence
```
.
├── src/
│   ├── address.py       # Génère les adresses par commune
│   ├── config.py        # Paramètres globaux (communes, dates, voyageurs, chemins)
│   ├── extractor.py     # Scraping (Selenium)
│   ├── main.py          # Lancement du scraping (utilisé par run.py)
│   ├── parser.py        # Parsing HTML → Excel
│   └── run.py           # Point d’entrée utilisateur
├── data/                # Fichiers HTML / JSON sauvegardés
├── outputs/             # Fichiers Excel générés
└── requirements.txt
```

## Installation
1. Cloner le projet :
   ```bash
   git clone https://github.com/ton-repo/scraper-airbnb.git
   cd scraper-airbnb
   ```

2. Créer un environnement virtuel et installer les dépendances :
   ```bash
   python -m venv .venv
   .venv\Scripts\activate      # Windows
   source .venv/bin/activate   # Linux/Mac

   pip install -r requirements.txt
   ```

3. Vérifie que **Google Chrome** et **ChromeDriver** sont installés.

## Utilisation

### Scraper une commune
```bash
python src/run.py scrape --commune Marseille
```
👉 Les fichiers HTML/JSON sont sauvegardés dans `data/Marseille/`.

### Parser les annonces en Excel
```bash
python src/run.py parse --commune Marseille
```
👉 Le fichier Excel est généré dans `outputs/donnees_Marseille.xlsx`.

## 🛠️ Configuration
Toutes les options se trouvent dans [`src/config.py`](src/config.py) :
- Communes ciblées
- Nombre de voyageurs
- Périodes de scraping
- Chemins de sauvegarde

## Limitations
- Airbnb change régulièrement son code → il faudra peut-être adapter les sélecteurs.
- Le scraping massif peut être lent et détecté par Airbnb.

