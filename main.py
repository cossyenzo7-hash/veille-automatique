import os
import json
from datetime import datetime
from zoneinfo import ZoneInfo
from pathlib import Path
import requests

BENIN = ZoneInfo("Africa/Porto-Novo")

DOSSIER = Path("archives")
DOSSIER.mkdir(exist_ok=True)

def envoyer_notification(message):
    token = os.getenv("PUSHOVER_TOKEN")
    user = os.getenv("PUSHOVER_USER")

    if not token or not user:
        print("Clés Pushover manquantes.")
        return

    requests.post(
        "https://api.pushover.net/1/messages.json",
        data={
            "token": token,
            "user": user,
            "title": "Veille documentaire",
            "message": message
        },
        timeout=15
    )

def enregistrer_publication(site, titre, url, auteur="Inconnu"):
    maintenant = datetime.now(BENIN)

    publication = {
        "site": site,
        "titre": titre,
        "url": url,
        "auteur": auteur,
        "date_detection": maintenant.isoformat()
    }

    nom = maintenant.strftime("%Y%m%d_%H%M%S_%f") + ".json"

    with open(DOSSIER / nom, "w", encoding="utf-8") as fichier:
        json.dump(publication, fichier, ensure_ascii=False, indent=4)

    envoyer_notification(
        f"Nouvelle publication détectée sur {site}\n"
        f"Titre : {titre}\n"
        f"Lien : {url}\n"
        f"Détection : {maintenant.strftime('%d/%m/%Y à %H:%M:%S')}"
    )

if __name__ == "__main__":
    print("Système de veille documentaire initialisé.")
