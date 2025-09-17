# main.py
from config import NB_VOYAGEURS_LIST, NOMBRE_PAGES_MAX, NUMERO_ENREGISTREMENT
from config import get_periodes_valides, get_paths
from extractor import trouver_annonce_par_ne
from address import construire_adresses

def lancer_scraping(communes):
    """
    Lance le scraping pour une ou plusieurs communes.
    communes: liste de noms de communes (ex: ["Marseille"])
    """
    print("[Scraper Airbnb]")
    print("Chargement des périodes valides...")
    periodes = get_periodes_valides()

    resultats = []

    for commune in communes:
        print(f"\n==== {commune.upper()} ====")
        adresses = construire_adresses(commune)
        for adresse in adresses:
            for (date_debut, date_fin) in periodes:
                for nb_voyageurs in NB_VOYAGEURS_LIST:
                    print(f"\nRecherche : {adresse} | {date_debut} → {date_fin} | {nb_voyageurs} voyageurs")
                    url_trouvee, donnees, nb_nouvelles = trouver_annonce_par_ne(
                        commune, NUMERO_ENREGISTREMENT, adresse,
                        date_debut, date_fin, nb_voyageurs,
                        max_pages=NOMBRE_PAGES_MAX
                    )
                    resultats.append({
                        "commune": commune,
                        "adresse": adresse,
                        "date_debut": date_debut,
                        "date_fin": date_fin,
                        "nb_voyageurs": nb_voyageurs,
                        "url_trouvee": url_trouvee,
                        "donnees": donnees,
                        "nb_nouvelles": nb_nouvelles
                    })

    print("\n===== Résumé =====")
    for r in resultats:
        print(f"{r['commune']} | {r['adresse']} | {r['date_debut']} - {r['date_fin']} | "
              f"{r['nb_voyageurs']} voyageurs | Nouvelles: {r['nb_nouvelles']} | "
              f"Annonce trouvée: {r['url_trouvee']}")

    return resultats


if __name__ == "__main__":
    # Mode test direct : scrape uniquement Marseille
    lancer_scraping(["Marseille"])
