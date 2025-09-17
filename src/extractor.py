# src/extractor.py
import os
import json
import time
import re
from datetime import datetime
from bs4 import BeautifulSoup
from selenium import webdriver
from selenium.webdriver.chrome.options import Options
from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC

# Utilitaires internes (à déplacer dans utils.py plus tard)
def extraire_id(url):
    match = re.search(r"/rooms/(\d+)", url)
    return match.group(1) if match else None

def extraire_numero_enregistrement(soup):
    span = soup.find("span", string=lambda s: s and "Numéro d'enregistrement" in s)
    if span:
        for elem in span.next_siblings:
            if isinstance(elem, str) and elem.strip():
                return elem.strip()
            elif hasattr(elem, "get_text"):
                return elem.get_text(strip=True)
    return None

def attendre_chargement_complet(driver, timeout=30):
    WebDriverWait(driver, timeout).until(
        lambda d: d.execute_script("return document.readyState") == "complete"
    )

def initialiser_driver(headless=False):
    options = Options()
    options.add_argument("--log-level=3")   # réduit les logs Chrome
    options.add_experimental_option("excludeSwitches", ["enable-logging"])

    if headless:
        options.add_argument("--headless=new")
    options.add_argument("--no-sandbox")
    options.add_argument("--disable-gpu")
    options.add_argument("--window-size=1280,800")
    return webdriver.Chrome(options=options)

def traiter_et_archiver(html, index, dossier_html, dossier_json, url):
    soup = BeautifulSoup(html, "html.parser")
    date_str = datetime.now().strftime('%Y%m%d_%H%M%S')
    nom_fichier = f"{index}_soup_{date_str}"

    os.makedirs(dossier_html, exist_ok=True)
    os.makedirs(dossier_json, exist_ok=True)

    chemin_html = os.path.join(dossier_html, nom_fichier + ".html")
    chemin_json = os.path.join(dossier_json, nom_fichier + ".json")

    with open(chemin_html, "w", encoding="utf-8") as f:
        f.write(soup.prettify())

    data = {
        "url": url,
        "html_file": chemin_html,
        "registration_number": extraire_numero_enregistrement(soup)
    }
    with open(chemin_json, "w", encoding="utf-8") as f:
        json.dump(data, f, ensure_ascii=False, indent=2)
    return data

def load_cache(cache_file):
    if os.path.exists(cache_file):
        try:
            with open(cache_file, "r", encoding="utf-8") as f:
                return set(json.load(f))
        except Exception:
            return set()
    return set()

def save_cache(cache_ids, cache_file):
    with open(cache_file, "w", encoding="utf-8") as f:
        json.dump(list(cache_ids), f, ensure_ascii=False, indent=2)

def format_address(address):
    return address.replace(" ", "-")

# ✨ Fonction principale appelée depuis main.py
def trouver_annonce_par_ne(commune, numero_enregistrement, adresse_recherche, date_debut, date_fin, nb_voyageurs, max_pages):
    from config import get_paths
    paths = get_paths(commune)
    cache_file = paths["cache"]
    dossier_html = paths["html"]
    dossier_json = paths["json"]

    os.makedirs(dossier_html, exist_ok=True)
    os.makedirs(dossier_json, exist_ok=True)

    url_recherche = (
        f"https://www.airbnb.fr/s/{format_address(adresse_recherche)}/homes?"
        f"monthly_start_date={date_debut}&monthly_end_date={date_fin}&adults={nb_voyageurs}&flexible_date_search_filter_type=6"
    )

    driver = initialiser_driver(headless=False)
    cache_ids = load_cache(cache_file)
    urls_uniques = set()
    compteur_nouvelles = 0

    try:
        driver.get(url_recherche)
        for _ in range(max_pages):
            WebDriverWait(driver, 15).until(
                EC.presence_of_element_located((By.CSS_SELECTOR, '[itemprop="itemListElement"]'))
            )
            time.sleep(1)
            liens = driver.find_elements(By.CSS_SELECTOR, '[itemprop="itemListElement"] a')
            for a in liens:
                href = a.get_attribute("href")
                if href and "/rooms/" in href:
                    urls_uniques.add(href)


            try:
                bouton_suivant = WebDriverWait(driver, 5).until(
                    EC.element_to_be_clickable((By.CSS_SELECTOR, '[aria-label="Suivant"]'))
                )
                bouton_suivant.click()
            except Exception:
                break  # plus de pages

        for index, url in enumerate(urls_uniques, 1):
            id_annonce = extraire_id(url)
            if not url or id_annonce is None or id_annonce in cache_ids:
                continue
            compteur_nouvelles += 1

            driver.get(url)
            attendre_chargement_complet(driver, timeout=5)
            time.sleep(1)
            driver.execute_script("window.scrollTo(0, document.body.scrollHeight);")
            time.sleep(1)

            WebDriverWait(driver, 10).until(EC.presence_of_element_located((By.TAG_NAME, 'body')))
            data = traiter_et_archiver(driver.page_source, index, dossier_html, dossier_json, url)
            cache_ids.add(id_annonce)
            if index % 5 == 0:
                save_cache(cache_ids, cache_file)

            if data.get("registration_number") == numero_enregistrement:
                print(f"\n✅ Trouvé : {url}")
                print(f"Nombre de nouvelles annonces récupérées : {compteur_nouvelles}")
                return url, [data], compteur_nouvelles

        print("Aucune annonce avec ce numéro d'enregistrement trouvée.")
        print(f"Nombre de nouvelles annonces récupérées : {compteur_nouvelles}")
        return None, [], compteur_nouvelles

    finally:
        save_cache(cache_ids, cache_file)
        driver.quit()
