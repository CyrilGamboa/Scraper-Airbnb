# src/config.py
import os
from datetime import datetime, timedelta
from vacances_scolaires_france import SchoolHolidayDates

# ✔ Communes cibles
COMMUNES = [
    "Marseille", "Nice", "Montpellier", "Nantes",
    "Gruissan", "Strasbourg", "Bayonne", "Biarritz"
]

# ✔ Nombre de voyageurs
NB_VOYAGEURS_LIST = [
    #1,
                      3#, 5
                      ]

# ✔ Nombre de pages max par recherche
NOMBRE_PAGES_MAX = 10000

# ✔ Numéro d'enregistrement cible (si filtrage)
NUMERO_ENREGISTREMENT = "XXXXXXXXXXXXXXX"  # ou None si on veut tout garder

# ✔ Périodes de scraping par défaut (aujourd'hui → dans 11 mois)
AUJOURDHUI = datetime.now()
DATE_DEBUT = AUJOURDHUI.strftime('%Y-%m-%d')
DATE_FIN = (AUJOURDHUI + timedelta(days=330)).strftime('%Y-%m-%d')
PERIODES_PERSONNALISEES = [(DATE_DEBUT, DATE_FIN)]

# ✔ Vacances scolaires pour l'année
def get_vacances_scolaires(annee: int) -> list:
    vacances = SchoolHolidayDates()
    data_A = vacances.holidays_for_year_and_zone(annee, "A")
    data_B = vacances.holidays_for_year_and_zone(annee, "B")
    data_C = vacances.holidays_for_year_and_zone(annee, "C")

    def extraire_periodes(data, zone_key):
        dates = sorted(data.keys())
        periodes = []
        current = None
        for d in dates:
            info = data[d]
            if info.get(zone_key):
                nom = info.get('nom_vacances', 'Vacances')
                if current is None:
                    current = {'name': nom, 'start': d, 'end': d}
                elif nom == current['name'] and (d - current['end']).days == 1:
                    current['end'] = d
                else:
                    periodes.append((
                        current['start'].strftime('%Y-%m-%d'),
                        current['end'].strftime('%Y-%m-%d')
                    ))
                    current = {'name': nom, 'start': d, 'end': d}
            elif current is not None:
                periodes.append((
                    current['start'].strftime('%Y-%m-%d'),
                    current['end'].strftime('%Y-%m-%d')
                ))
                current = None
        if current is not None:
            periodes.append((
                current['start'].strftime('%Y-%m-%d'),
                current['end'].strftime('%Y-%m-%d')
            ))
        return periodes

    vacances_A = extraire_periodes(data_A, "vacances_zone_a")
    vacances_B = extraire_periodes(data_B, "vacances_zone_b")
    vacances_C = extraire_periodes(data_C, "vacances_zone_c")
    return list(set(vacances_A + vacances_B + vacances_C))

VACANCES_2025 = get_vacances_scolaires(2025)

# ✔ Fusion des périodes persos et vacances
ALL_PERIODES = PERIODES_PERSONNALISEES + VACANCES_2025

# ✔ Filtrage des périodes passées
def get_periodes_valides():
    today = datetime.now().date()
    uniques = list(dict.fromkeys(ALL_PERIODES))
    return [(d1, d2) for (d1, d2) in uniques if datetime.strptime(d2, "%Y-%m-%d").date() >= today]

# ✔ Répertoires de base
def get_paths(commune):
    base = os.path.join("data", commune)
    return {
        "html": os.path.join(base, "soups_html"),
        "json": os.path.join(base, "soups_json"),
        "cache": os.path.join("data", f"cache_ids_{commune}.json"),
        "excel": os.path.join("outputs", f"donnees_{commune}.xlsx")
    }