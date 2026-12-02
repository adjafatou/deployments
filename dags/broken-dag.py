from airflow import DAG

with DAG(
    dag_id="broken_dag",
    schedule="@daily",
    start_date="2026-01-01",
    catchup=False,
):
    ceci_est_une_erreur_python