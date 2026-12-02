from datetime import datetime, timedelta

from airflow.providers.docker.operators.docker import DockerOperator
from airflow.sdk import DAG

with DAG(
    dag_id='kraken-bootstrap-prod',
    schedule='0 6 * * *',
    start_date=datetime(2026, 11, 1),
    catchup=False,
    default_args={"retries": 2, "retry_delay": timedelta(minutes=5)},
    tags=["kraken", 'commit:aa134e6c8769074b4d3d869e4a3acfc4acc4b36a'],
):
    DockerOperator(
        task_id="run_job",
        image='ghcr.io/adjafatou/kraken-bootstrap@sha256:8e4ee3541ee5018498cc7d43352b2e1aba6bca2381e170e0118c89213aa3e9bd',
        execution_timeout=timedelta(minutes=30),
        mount_tmp_dir=False,
        auto_remove="success",
        environment={},
    )
