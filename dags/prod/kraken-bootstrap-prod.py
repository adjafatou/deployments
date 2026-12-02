from datetime import datetime, timedelta

from airflow.providers.docker.operators.docker import DockerOperator
from airflow.sdk import DAG

with DAG(
    dag_id='kraken-bootstrap-prod',
    schedule='0 6 * * *',
    start_date=datetime(2026, 11, 1),
    catchup=False,
    default_args={"retries": 2, "retry_delay": timedelta(minutes=5)},
    tags=["kraken", 'commit:924e589b74d4846ae20df13bbeb39e64a5c27da3'],
):
    DockerOperator(
        task_id="run_job",
        image='ghcr.io/adjafatou/kraken-bootstrap@sha256:7ecd3148df7c4d3cca52dad4b49711f29d8590c8fb088fa198442c90dd198118',
        execution_timeout=timedelta(minutes=30),
        mount_tmp_dir=False,
        auto_remove="success",
        environment={},
    )
