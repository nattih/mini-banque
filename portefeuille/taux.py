# Module de conversion FCFA (XAF) vers autres devises via API

import requests # importation du package request pour les API
# URL de l'API
URL_API = "https://open.er-api.com/v6/latest/XAF"

# recuperation de taux de change via l'API avec des message en cas 'échec... sinon retourn un tables de devise et sont taux de change
def get_taux(devise="EUR"):
    try:
        reponse = requests.get(URL_API, timeout=5)
        reponse.raise_for_status()       # lève une exception si status != 200
        data = reponse.json()
    except requests.RequestException as e:
        raise ValueError(f"Erreur réseau : {e}")

    if data.get("result") != "success":
        raise ValueError("L'API a renvoyé une erreur")

    if devise not in data["rates"]:
        raise ValueError(f"Devise inconnue : {devise}")

    return data["rates"][devise]

# conversion avec la devise cible cas  ici, EUR

def convertir(montant_fcfa, devise="EUR"):
    taux = get_taux(devise)
    return montant_fcfa * taux