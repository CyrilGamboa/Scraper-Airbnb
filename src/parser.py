# src/parser.py
import os
import glob
import re
import pandas as pd
from bs4 import BeautifulSoup

def clean_illegal_characters(text):
    if isinstance(text, str):
        illegal = re.compile(r'[\x00-\x08\x0B-\x0C\x0E-\x1F]')
        return illegal.sub("", text)
    return text

def extraire_depuis_html(fichier_html):
    with open(fichier_html, "r", encoding="utf-8") as f:
        html = f.read()
    soup = BeautifulSoup(html, "html.parser")

    h1_tag = soup.find("h1", class_=lambda x: x and "hpipapi" in x)
    h2_tag = soup.find("h2", class_=lambda x: x and "hpipapi" in x)
    titre = h1_tag.get_text(strip=True) if h1_tag else None
    sous_titre = h2_tag.get_text(strip=True) if h2_tag else None

    meta_title = soup.find("meta", property="og:title")
    meta_url = soup.find("meta", property="og:url")
    title = meta_title["content"] if meta_title else None
    url = meta_url["content"] if meta_url else None

    description = None
    found = False
    for meta in soup.find_all("meta"):
        if found and "content" in meta.attrs:
            description = meta["content"]
            break
        if meta.get("property") == "og:url":
            found = True

    numero_enreg = None
    span = soup.find("span", class_="_g5uevq", string=lambda s: s and "Numéro d'enregistrement" in s)
    if span:
        sibling = span.next_sibling
        while sibling and ((isinstance(sibling, str) and not sibling.strip()) or (hasattr(sibling, "name") and sibling.name == "br")):
            sibling = sibling.next_sibling
        if sibling:
            numero_enreg = sibling.get_text(strip=True) if hasattr(sibling, "get_text") else sibling.strip()

    # Extraction typologie secondaire (og:title)
    typologie = commune_ = note = nb_chambres = nb_lits = salle_bain = None
    if title:
        parts = [p.strip() for p in title.split("·")]
        if len(parts) >= 6:
            typologie, commune_, note, nb_chambres, nb_lits, salle_bain = parts[:6]

    # Prix depuis description
    prix = None
    if description:
        match = re.search(r"\b(\d+)\s*€", description)
        if match:
            prix = int(match.group(1))

    return {
        "Fichier": os.path.basename(fichier_html),
        "Titre": titre,
        "Sous_titre": sous_titre,
        "URL": url,
        "Description": title,
        "Description_2": description,
        "Numero_Enregistrement": numero_enreg,
        "Typologie": typologie,
        "Commune": commune_,
        "Note": note,
        "Nb_Chambres": nb_chambres,
        "Nb_Lits": nb_lits,
        "Spec_Salle_de_bain": salle_bain,
        "Prix": prix
    }

def parser_dossier_html(commune, dossier_html, path_export_xlsx):
    fichiers = glob.glob(os.path.join(dossier_html, "*.html"))
    donnees = [extraire_depuis_html(f) for f in fichiers]
    df = pd.DataFrame(donnees)

    # Nettoyage des caractères illégaux
    df = df.apply(lambda col: col.map(clean_illegal_characters))

    # Création du dossier export si nécessaire
    dossier_parent = os.path.dirname(path_export_xlsx)
    os.makedirs(dossier_parent, exist_ok=True)

    df.to_excel(path_export_xlsx, index=False)
    print(f"\n✅ Export vers Excel terminé : {path_export_xlsx} ({len(df)} lignes)")
