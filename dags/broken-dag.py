from datetime import datetime

from airflow import DAG

with DAG(
    dag_id="broken_dag",
    schedule="@daily",
    start_date=datetime(2026, 1, 1),
    catchup=False,
):
    pass