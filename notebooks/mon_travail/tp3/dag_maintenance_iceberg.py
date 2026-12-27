"""Maintenance des tables Iceberg du TP 3, chaque dimanche à 3 h."""
from datetime import datetime, timedelta

from airflow.providers.standard.operators.bash import BashOperator
from airflow.sdk import DAG

TP3 = "/home/etudiant/work/notebooks/mon_travail/tp3"

with DAG(
    dag_id="maintenance_iceberg",
    description="Maintenance hebdomadaire des tables Iceberg",
    schedule="0 3 * * 0",
    start_date=datetime(2026, 1, 1),
    catchup=False,
    max_active_runs=1,
    default_args={
        "retries": 2,
        "retry_delay": timedelta(minutes=1)
    },
    tags=["tp3", "lakehouse", "maintenance"]
) as dag:

    compacter_et_purger = BashOperator(
        task_id="compacter_et_purger",
        bash_command=(
            f"cd {TP3}/pipeline && python maintenance.py"
        )
    )