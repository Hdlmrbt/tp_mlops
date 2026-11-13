# TP6 - Comparaison : réglage manuel, FLAML, H2O AutoML

| Critère | TP3 (réglage manuel) | FLAML (service port 8101) | H2O AutoML (service port 8100) |
|---|---|---|---|
| Modèle retenu | RandomForest, 500 arbres, profondeur 16 | LightGBM (run flaml-25-essais) | StackedEnsemble_AllModels_1 |
| F1 (jeu de test) | 0,8669 | 0,8359 | 0,8613 |
| Rappel sur les fraudes | 0,8507 (test) | à remplir | 0,82 (validation croisée) |
| Précision sur les fraudes | 0,8837 (test) | à remplir | 0,82 (validation croisée) |
| AUC | 0,9872 (test) | non mesurée | 0,9856 (CV, GBM_1) / 0,9870 (CV, ensemble) |
| Durée de la recherche | non journalisée | 25 essais (flaml-25-essais) | non journalisée |
| Latence médiane | non mesurée | 15,1 ms | 482,4 ms |
| Latence p95 | non mesurée | 19,2 ms | 512,2 ms |
| Sortie du service | - | classe seule | classe et probabilités (p0, p1) |
| Dépendance externe | aucune | aucune | serveur H2O (port 54321) |
| Après arrêt de H2O | - | 200, répond | 400, H2OKeyNotFoundArgumentException |
| Explicabilité | élevée | moyenne | faible (ensemble) |
| Reproductibilité | random_state fixé | dépend du budget | seed=42, max_models=10 |

## Effet du budget FLAML (TP5)

| Budget | Modèle | F1 | Durée réelle |
|---|---|---|---|
| 10 s | LightGBM | 0,8514 | 10,3 s |
| 60 s | XGBoost | 0,8359 | 60,2 s |
| 120 s | XGBoost | 0,8550 | 120,4 s |

## Commentaire

Le réglage manuel du TP 3 obtient le meilleur F1 (0,8669), devant H2O (0,8613) et
FLAML (0,8359 pour le modèle déployé). Avec environ 134 fraudes dans le test, ces
écarts correspondent à quelques transactions et ne suffisent pas à départager les
modèles. L'AutoML ne bat donc pas ici un réglage manuel raisonnable, et un budget
plus long ne garantit pas un meilleur résultat (10 s bat 60 s). La latence est le
critère décisif : 482 ms pour H2O contre 15 ms pour FLAML, soit un rapport d'environ 32.
H2O dépend en plus d'un serveur externe dont la perte rend le service inutilisable
sans que /ping le détecte. Pour autoriser un paiement en temps réel, on retient un modèle
embarqué (FLAML ou le RandomForest du TP 3), pas l'ensemble H2O.