from datetime import datetime
from zoneinfo import ZoneInfo

def creer_rapport():
    heure = datetime.now(
        ZoneInfo("Africa/Porto-Novo")
    )

    rapport = f"""
    RAPPORT DE VEILLE
    Date : {heure.strftime('%d/%m/%Y')}
    Heure : {heure.strftime('%H:%M:%S')}

    Surveillance des sources publiques.
    Aucune affirmation non vérifiée
    ne doit être considérée comme un fait.
    """

    with open("rapport.txt", "w", encoding="utf-8") as fichier:
        fichier.write(rapport)

    print("Rapport créé avec succès !")

if __name__ == "__main__":
    creer_rapport()
