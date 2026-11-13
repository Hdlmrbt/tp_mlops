import mlflow, pandas as pd
pd.set_option('display.width', 250); pd.set_option('display.max_columns', None)
mlflow.set_tracking_uri('http://127.0.0.1:5000')
for exp in ['tp3-registre', 'tp5-automl', 'tp6-automl-deploiement']:
    df = mlflow.search_runs(experiment_names=[exp])
    cols = ['tags.mlflow.runName'] + [c for c in df.columns if c.startswith(('metrics.', 'params.'))]
    print('==', exp)
    print(df[cols].to_string(index=False))