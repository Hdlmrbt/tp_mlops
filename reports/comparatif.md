| Approche | F1 cl. 1 | Temps humain | Temps machine | Cout | Explicabilite | Export |
|---|---|---|---|---|---|---|
| Manuel (TP 3) | 0.8669 | ~2 h | 5 min | 0 MAD | totale | MLflow |
| FLAML 60 s | 0.8636 | 5 min | 1 min | 0 MAD | bonne (flaml.log) | MLflow |
| Orange, Grad. Boosting | 0.837 | ~15 min | < 10 s | 0 MAD | moyenne (visuelle) | .pkcls |
| KNIME, meilleur modele (GBT) | 0.5072 | ~20 min | < 30 s | 0 MAD | bonne (workflow) | .knwf |
| KNIME, composant AutoML (XGBoost) | 0.845 | ~10 min | ~3 min | 0 MAD | moyenne (vue AutoML) | workflow (Business Hub) |

### Recommandations
- **Manuel (TP 3)** : pour un modele critique en production exigeant un controle total, de l'explicabilite et une integration CI/CD + MLflow.
- **FLAML** : pour obtenir tres vite une excellente baseline proche du reglage manuel tout en restant en Python et tracable dans MLflow.
- **Orange** : pour l'exploration visuelle, la pedagogie et le prototypage rapide sans code, mais non adapte tel quel au deploiement.
- **KNIME (workflow manuel)** : pour les analystes metier souhaitant preparer et modeliser des donnees sans coder avec un bon controle des etapes.
- **KNIME (composant AutoML)** : pour automatiser la comparaison de modeles en low-code, avec mise en production possible via KNIME Business Hub.
