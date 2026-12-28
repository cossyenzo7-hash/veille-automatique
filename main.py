import os
import json
import hashlib
import requests

from pathlib import Path
from datetime import datetime
from zoneinfo import ZoneInfo

BENIN = ZoneInfo("Africa/Porto-Novo")

ARCHIVES = Path("archives")
ARCHIVES.mkdir(exist_ok=True)

def envoyer_notification(message):
    token = os.getenv("PUSHOVER_TOKEN")
    user = os.getenv("PUSHOVER_USER")

    if not token or not user:
        print("Secrets Pushover manquants.")
        return

    requests.post(
        "https://api.pushover.net/1/messages.json",
        data={
            "token": token,
            "user": user,
            "title": "Nouvelle publication détectée",
            "message": message
        },
        timeout=15
    ).raise_for_status()


def enregistrer_publication(site, titre, url, contenu, auteur="Inconnu"):
    maintenant = datetime.now(BENIN)

    empreinte = hashlib.sha256(
        f"{site}|{url}|{contenu}".encode("utf-8")
    ).hexdigest()

    fichier = ARCHIVES / f"{empreinte}.json"

    if fichier.exists():
        print("Publication déjà archivée.")
        return

    donnees = {
        "site": site,
        "titre": titre,
        "url": url,
        "auteur_public": auteur,
        "contenu_original": contenu,
        "date_detection_benin": maintenant.isoformat(),
        "empreinte_sha256": empreinte
    }

    fichier.write_text(
        json.dumps(donnees, ensure_ascii=False, indent=4),
        encoding="utf-8"
    )

    envoyer_notification(
        f"Site : {site}\n"
        f"Titre : {titre}\n"
        f"Auteur : {auteur}\n"
        f"Lien : {url}\n"
        f"Détection : {maintenant.strftime('%d/%m/%Y %H:%M:%S')}"
    )


if __name__ == "__main__":
    print("Archivage documentaire prêt.")
