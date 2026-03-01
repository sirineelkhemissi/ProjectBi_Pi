"""
Point d'entrée: connexion au DWH et exécution du job Transformation & Cleaning.
Exécutable sans Airflow: python run_etl.py
"""
import logging
import sys

from config import get_dwh_config
from jobs.cleaning import run_cleaning_job

logging.basicConfig(
    level=logging.INFO,
    format="%(asctime)s [%(levelname)s] %(name)s: %(message)s",
    handlers=[logging.StreamHandler(sys.stdout)],
)
logger = logging.getLogger(__name__)


def main():
    cfg = get_dwh_config()
    logger.info("Connexion: %s @ %s:%s", cfg.database, cfg.server, cfg.port)
    results = run_cleaning_job()
    ok = sum(1 for r in results.values() if r.get("status") == "ok")
    err = sum(1 for r in results.values() if r.get("status") == "error")
    logger.info("Terminé: %d tables OK, %d en erreur.", ok, err)
    for table, info in results.items():
        logger.info("  %s: %s", table, info)
    return 0 if err == 0 else 1


if __name__ == "__main__":
    sys.exit(main())
