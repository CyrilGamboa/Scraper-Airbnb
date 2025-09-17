# run.py
import argparse
import sys
from config import COMMUNES, get_paths
from main import lancer_scraping
from parser import parser_dossier_html

def main():
    parser = argparse.ArgumentParser(description="Scraper Airbnb - Extraction et Parsing")
    parser.add_argument("action", choices=["scrape", "parse"], help="Action à exécuter : scrape ou parse")
    parser.add_argument("--commune", type=str, default="Marseille", help="Commune à traiter (défaut: Marseille)")
    
    args = parser.parse_args()

    if args.commune not in COMMUNES:
        print(f"❌ La commune '{args.commune}' n'est pas dans la liste supportée : {COMMUNES}, merci de mettre à jour config.py puis relancer le script")
        sys.exit(1)

    paths = get_paths(args.commune)

    if args.action == "scrape":
        print(f"\n🚀 Lancement du scraping pour {args.commune}...")
        lancer_scraping([args.commune])
        print(f"✅ Scraping terminé. Fichiers HTML/JSON enregistrés dans : {paths['html']} / {paths['json']}")

    elif args.action == "parse":
        print(f"\n📊 Parsing des fichiers HTML pour {args.commune}...")
        parser_dossier_html(args.commune, paths["html"], paths["excel"])
        print(f"✅ Parsing terminé. Résultats enregistrés dans : {paths['excel']}")

if __name__ == "__main__":
    main()
