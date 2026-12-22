| Critere | Prefect (orchestrateur) | Node-RED (low-code) | Chaine CI (GitHub Actions / GitLab CI) |
|---|---|---|---|
| Declencheur | Planification (cron), API, clic dans l'UI | Evenement (bouton, minuterie, requete HTTP, erreur) | Evenement Git (push, pull request, tag) |
| Qui modifie | Equipe Data / MLOps (code Python) | Profil metier ou ops (interface visuelle) | Developpeurs / MLOps (fichier YAML) |
| En cas d'echec | Reessais automatiques, etat Failed, logs par tache | Noeud catch, alerte, journalisation d'incident | Bloque la fusion / le deploiement, notifie l'auteur |
| Versioning | Code Python (`flow_mlops.py`) dans Git | Export manuel `nodered/flows.json` dans Git | Fichier YAML (`.github/workflows/`) dans Git |
| Taches adaptees | Traitements ML/data recurrents et complexes | Brancher des evenements, supervision, alertes sans code | Valider le code (tests, lint, build) a chaque changement |

### Conclusion
Prefect execute et surveille des **traitements** recurrents ecrits en Python ; Node-RED branche ces traitements sur des **evenements** (clic, minuterie, panne) sans code ; une chaine CI valide le **code** a chaque modification. Les trois outils sont complementaires.
