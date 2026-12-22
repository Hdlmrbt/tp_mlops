# TP 10 - Bilan

## Mesures (étapes 6 et 7)

| Mesure | req/s | Médiane | p95 |
|---|---|---|---|
| Modèle chargé une seule fois | 16 | 60,3 ms | 113,7 ms |
| Modèle rechargé à chaque appel | 6 | 154,7 ms | 210,4 ms |
| 1 processus, 20 clients | 21 | 842,5 ms | 1428,2 ms |
| 2 processus, 20 clients | 28 | 633,2 ms | 1358,6 ms |

Recharger le modèle à chaque requête multiplie la latence médiane par environ 2,6.
Avec 2 processus, le débit augmente d'environ 33 % (de 21 à 28 req/s) et la médiane
baisse d'environ 25 %. Le gain est inférieur à un doublement, probablement parce que
les processus, le client de charge et les autres programmes partagent la même machine.
Mesures faites sur 127.0.0.1, port 8010, le port 8000 étant occupé.

## Sécurité (étapes 9 à 16)

| Pratique | Attaque | Brouillon | Version sécurisée |
|---|---|---|---|
| 1 HTTPS | espion | clé et données en clair | octets chiffrés |
| 2 Clé d'API | dictionnaire | admin trouvée en 11 essais | 14 essais refusés (401) |
| 3 Secrets | docker history | clé visible (image mauvais) | aucune clé |
| 4 Validation | entrées piégées | 200 ou 500 | 422 partout |
| 5 Limite de débit | 100 requêtes | 100 réponses 200 | 60 réponses 200, 40 réponses 429 |
| 6 Erreurs discrètes | montant = abc | 500 avec la trace complète | 422 court |
| 7 Sans privilèges | touch dans models/ | root, fichier créé (image mauvais) | app, Permission denied |
| 8 Journal | lecture des logs | clé et données journalisées | aucune donnée personnelle |
