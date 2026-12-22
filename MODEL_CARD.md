# Fiche modele - detection-fraude (foret du TP 3)
## Usage prevu
Signaler une transaction pour verification humaine. Le client recoit une raison et un contrefactuel.
## Usages exclus
Blocage definitif sans revue humaine (loi 09-08, art. 11). Octroi de credit.
## Donnees
transactions.csv, 5 000 lignes, 11,4 % de fraudes, version DVC du TP 4.
## Performances (test, 1 250 transactions)
F1 0.8636 - precision 0.8769 - rappel 0.8507.
## Explicabilite
SHAP (TreeExplainer) par decision ; graphiques globaux journalises dans MLflow.
Variables les plus influentes : montant, puis anciennete, nuit, freq_24h.
## Equite (groupe A/B fictif du TP)
Fausses alertes : A 1,08 % ; B 2,13 %. Variable proxy identifiee : anciennete.
## Alternatives interpretables mesurees
Logistique + log(montant) : F1 0.8593. EBM : F1 0.8538.
## Limites connues
- Modele limite a 4 variables (montant, anciennete, freq_24h, nuit).
- Les clients honnetes du groupe B (groupe fictif) subissent deux fois plus de fausses alertes (proxy : anciennete).
- Les explications LIME varient selon la graine : ne communiquer que les contributions stables.
- Les contrefactuels ne sont pas toujours actionnables (ex. anciennete).
- Une variable connue apres la decision provoque une fuite de donnees : controle par le flux Prefect.
- Performances a surveiller : le comportement des fraudeurs peut changer avec le temps.
## Revue
Auteurs : Houda Lamrabet - revue prevue dans 6 mois.

