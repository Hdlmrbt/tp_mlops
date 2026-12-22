
"""
Appelle l'API et affiche le code HTTP puis la réponse.

Exemples :
python appel.py GET http://localhost:8000/health
python appel.py POST http://localhost:8000/v1/predict montant=abc
python appel.py POST https://localhost:8443/v1/predict --cle MA_CLE

Le corps envoyé est le dossier de Mme Benali ; champ=valeur le modifie.
"""

import sys
import requests


def valeur(texte):
    """Convertit une chaîne en int ou float si possible."""
    for conversion in (int, float):
        try:
            return conversion(texte)
        except ValueError:
            pass
    return texte


def main():
    if len(sys.argv) < 3:
        print("Usage : python appel.py GET|POST URL [champ=valeur] [--cle MA_CLE]")
        sys.exit(1)

    methode = sys.argv[1].upper()
    url = sys.argv[2]
    args = sys.argv[3:]

    entetes = {}

    # Gestion de la clé API
    if "--cle" in args:
        i = args.index("--cle")

        if i + 1 >= len(args):
            print("Erreur : clé API manquante après --cle")
            sys.exit(1)

        entetes["X-API-Key"] = args[i + 1]
        args = args[:i] + args[i + 2:]

    # Dossier de base de Mme Benali
    corps = {
        "montant": 1800,
        "anciennete": 30,
        "freq_24h": 4,
        "nuit": 1
    }

    # Modification des champs envoyés
    for a in args:
        if "=" not in a:
            print(f"Argument invalide : {a}. Format attendu : champ=valeur")
            sys.exit(1)

        champ, texte = a.split("=", 1)
        corps[champ] = valeur(texte)

    try:
        r = requests.request(
            method=methode,
            url=url,
            headers=entetes,
            timeout=10,
            verify="certs/client.pem",
            json=corps if methode == "POST" else None
        )

        print(r.status_code, r.reason)
        print(r.text[:400])

    except requests.exceptions.RequestException as e:
        print("Erreur lors de l'appel API :", e)


if __name__ == "__main__":
    main()
