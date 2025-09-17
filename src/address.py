# src/address.py

def construire_adresses(commune):
    """
    Construit une liste d’adresses de recherche spécifiques pour une commune donnée.
    Permet d'augmenter la couverture géographique du scraping.
    """
    base_addresses = [
        f"{commune} centre ville France",
        f"{commune} marché France",
        f"{commune} touristique France",
        f"{commune} gare France",
        f"{commune} plage France",
    ]

    extra_addresses = {
        "Nice": [
            "Vieux port", "promenade des anglais", "musée", "château", "basilique", "cathédrale",
            "gare Riquier", "gare Thiers", "gare Nice Ville", "Massena", "Cimiez", "Vieux Nice",
            "Cours Saleya", "Parc Phoenix", "Colline du Château", "Place Garibaldi",
            "Place Massena", "Place Rossetti", "Place du Palais de Justice"
        ],
        "Marseille": [
            "vieux port", "plage", "calanques", "stade", "parc", "musée", "château", "basilique",
            "cathédrale", "Vélodrome", "Notre dame de la garde",
            *[f"{i}ème arrondissement" for i in range(1, 17)]
        ],
        "Montpellier": [
            "gare", "centre ville", "marché", "Comedie", "Odysseum", "Antigone", "Corum",
            "Arceaux", "Peyrou", "Panacée", "Fabre", "Jardin des plantes", "Château d'eau",
            "Place de la Comédie", "Place de la Canourgue", "Place du Peyrou"
        ],
        "Gruissan": [
            "Les Hameaux de la Plage", "Rue Espert", "Rue Du Compas", "Rue Du Radoub", "Rue De La Hune",
            "Avenue Des Plages", "Rue des Genêts", "Rpe Pech des Moulins", "Les Rocailles II",
            "Rue Loro de Ciuffenna", "Boulevard De La Corderie", "Boulevard Victor Hugo",
            "Rue De L'Astrolabe", "Grand'Rue", "Résidence Les Mers Du Sud", "Avenue De La Pérouse",
            "Rue Du Filoir", "Avenue De L'Aiglefin", "Victoria", "Avenue Des Quatre Vents",
            "Rue Du Loch", "Passage De La Trinquette", "Place De La Bonance", "Avenue Des Dunes",
            "Tour Barberousse", "Notre-Dame-des-Auzils", "Le Salin de Gruissan",
            "Eglise Notre-Dame-de-l'Assomption", "Gare"
        ],
        "Strasbourg": [
            "centre ville", "gare", "marché", "Marché de noël", "touristique"
        ],
        "Bayonne": [
            "centre ville", "gare", "marché", "plage", "touristique"
        ],
        "Biarritz": [
            "centre ville", "gare", "marché", "plage", "touristique"
        ]
    }

    # Formatage final
    adresses = base_addresses[:]
    for extra in extra_addresses.get(commune, []):
        adresses.append(f"{commune} {extra} France")
    return adresses
