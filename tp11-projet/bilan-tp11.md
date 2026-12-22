# TP 11 - Bilan

Parcours mobile : React Native. Appareil : navigateur.

## Contrat (étape 3)

| Champ envoyé | Type | Bornes | Champ renvoyé | Type |
|---|---|---|---|---|
| montant | nombre | > 0 et <= 1 000 000 | fraude | booléen |
| anciennete | entier | 0 à 600 | probabilite | nombre |
| freq_24h | entier | 0 à 500 | version_modele | texte |
| nuit | entier | 0 ou 1 | id_requete | texte |

Codes : 200 (succès), 401 (clé absente ou invalide), 422 (données refusées), 429 (trop de requêtes).

## Flask et Django (étapes 4 à 9)

| Test | Flask v1 | Flask v2 | Django |
|---|---|---|---|
| Mme Benali | Fraude probable, 0.8899 | Fraude probable, 0.8899 | Fraude probable, 0.8899, version et référence |
| montant = -5 | Transaction normale, 0.0011 (absurde) | Valeur hors bornes : montant | Refusé par le formulaire, aucun appel à l'API |
| API arrêtée | (sans objet) | (sans objet) | Service de prediction indisponible, reessayez plus tard. |

## Plan de tests (étape 17)

| # | Test | Message attendu | Obtenu | Capture |
|---|---|---|---|---|
| 1 | Mme Benali | verdict, 0.8899, version, référence | verdict, 0.8899, version, référence | oui |
| 2 | montant = -5 | Donnees saisies invalides. | Donnees saisies invalides. | oui |
| 3 | mauvaise clé | Application non autorisee. | Application non autorisee. | oui |
| 4 | conteneur arrêté | Pas de connexion / Service indisponible | Pas de connexion au service. / Service de prediction indisponible | oui |
| 5 | API muette | Le service ne repond pas, reessayez. | Le service ne repond pas, reessayez. | oui |
| 6 | sans CORS (web) | Pas de connexion au service. | Pas de connexion au service. | oui |
| 7 | Django, montant -5 | refusé, aucune ligne dans le journal | refusé, aucune ligne dans le journal | oui |
| 8 | mode avion (téléphone) | Pas de connexion au service. | non testé (pas de téléphone) | non |

## Trace (étape 16)

Référence application : 58ed3952 Référence Django : bb3edc03
Lignes du journal : prediction id=58ed3952 et prediction id=bb3edc03

