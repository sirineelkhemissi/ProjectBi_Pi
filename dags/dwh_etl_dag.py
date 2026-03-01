"""
DAG Airflow: Transformation & Cleaning DWH
- Master job qui orchestre les sub-jobs (cleaning par table / global).
- Monitoring & logs via Airflow (logs des tâches + résumé final).
"""
import logging
import sys
from pathlib import Path

# Ajouter la racine du projet au path pour les imports
project_root = Path(__file__).resolve().parents[1]
if str(project_root) not in sys.path:
    sys.path.insert(0, str(project_root))

from airflow import DAG
from airflow.operators.python import PythonOperator
from airflow.utils.dates import days_ago

logger = logging.getLogger(__name__)

DEFAULT_ARGS = {
    "owner": "pi-bi",
    "depends_on_past": False,
    "email_on_failure": False,
    "email_on_retry": False,
    "retries": 1,
}


def run_cleaning_subjob(**context):
    """Sub-job: exécute le cleaning sur le DWH et push le résumé dans XCom."""
    from jobs.cleaning import run_cleaning_job

    results = run_cleaning_job()
    context["ti"].xcom_push(key="cleaning_results", value=results)
    for table, info in results.items():
        logger.info("Table %s: %s", table, info)
    return results


def monitoring_summary(**context):
    """Task monitoring: lit les résultats du cleaning et log un résumé."""
    ti = context["ti"]
    results = ti.xcom_pull(task_ids="cleaning_subjob", key="cleaning_results") or {}
    ok = sum(1 for r in results.values() if r.get("status") == "ok")
    err = sum(1 for r in results.values() if r.get("status") == "error")
    logger.info("=== Monitoring: %d tables OK, %d en erreur ===", ok, err)
    for table, info in results.items():
        logger.info("  %s: %s", table, info)
    return {"ok": ok, "error": err, "details": results}


with DAG(
    dag_id="dwh_transformation_cleaning",
    default_args=DEFAULT_ARGS,
    description="Transformation & Cleaning DWH (normalize, typed, no duplicates/nulls)",
    schedule_interval="@daily",
    start_date=days_ago(1),
    tags=["dwh", "etl", "cleaning"],
    catchup=False,
) as dag:

    cleaning_subjob = PythonOperator(
        task_id="cleaning_subjob",
        python_callable=run_cleaning_subjob,
    )

    monitoring_logs = PythonOperator(
        task_id="monitoring_summary",
        python_callable=monitoring_summary,
    )

    cleaning_subjob >> monitoring_logs
