"""
Connexion SQL Server - utilisation de la config centralisée.
"""
import logging
from contextlib import contextmanager
from typing import Generator

import pyodbc

from config import get_dwh_config

logger = logging.getLogger(__name__)


@contextmanager
def get_dwh_connection():
    """Contexte de connexion à la base DWH (fermeture automatique)."""
    cfg = get_dwh_config()
    conn = None
    try:
        conn = pyodbc.connect(cfg.get_connection_string())
        logger.info("Connexion DWH établie: %s", cfg.database)
        yield conn
    finally:
        if conn:
            conn.close()
            logger.debug("Connexion DWH fermée.")
