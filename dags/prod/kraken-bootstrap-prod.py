from datetime import datetime, timedelta

from airflow.providers.docker.operators.docker import DockerOperator
from airflow.sdk import DAG

with DAG(
    dag_id='kraken-bootstrap-prod',
    schedule='0 7 * * *',
    start_date=datetime(2026, 11, 1),
    catchup=False,
    default_args={"retries": 2, "retry_delay": timedelta(minutes=5)},
    tags=["kraken", 'commit:0c7bf9d4cac334e9c2fda6c55b68d44cee2a6a3e'],
):
    DockerOperator(
        task_id="run_job",
        image='ghcr.io/adjafatou/kraken-bootstrap@sha256:fcf2feecaa14c1994011ee0b1ea07111bf1e376bc6a1010825782d79e4306915',
        execution_timeout=timedelta(minutes=30),
        mount_tmp_dir=False,
        auto_remove="success",
        environment={},
    )
