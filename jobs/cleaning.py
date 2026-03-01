"""
Transformation & Cleaning: normalize, typed, no duplicates/nulls.
Travaille sur les tables du DWH (Dim_*, Fact_*).
"""
import logging
from typing import Any, Optional

import pandas as pd
import pyodbc

from config import get_dwh_config
from db import get_dwh_connection

logger = logging.getLogger(__name__)

# Tables DWH à traiter (schéma dbo)
DWH_TABLES = [
    "dbo.Dim_Acitivity_Type",
    "dbo.Dim_Date",
    "dbo.Dim_Encadrement",
    "dbo.Dim_Holiday",
    "dbo.Dim_Lieu",
    "dbo.Dim_Unite",
    "dbo.Fact_Scouts_Factory",
]


def _normalize_string_columns(df: pd.DataFrame) -> pd.DataFrame:
    """Normalisation: trim, suppression espaces multiples."""
    for col in df.select_dtypes(include=["object"]).columns:
        df[col] = df[col].astype(str).str.strip().str.replace(r"\s+", " ", regex=True)
    return df


def _ensure_typed(df: pd.DataFrame) -> pd.DataFrame:
    """Typage: inférence et conversion des types (dates, numériques, etc.)."""
    for col in df.columns:
        if df[col].dtype == "object":
            # tentative conversion date
            try:
                df[col] = pd.to_datetime(df[col], errors="coerce")
            except Exception:
                pass
        # les colonnes déjà numériques restent telles quelles
    return df


def _remove_duplicates(df: pd.DataFrame) -> pd.DataFrame:
    """Suppression des doublons."""
    before = len(df)
    df = df.drop_duplicates()
    removed = before - len(df)
    if removed:
        logger.info("Doublons supprimés: %d", removed)
    return df


def _handle_nulls(
    df: pd.DataFrame, drop_threshold: Optional[float] = None, fill_str: str = ""
) -> pd.DataFrame:
    """
    Gestion des nulls: optionnellement supprimer les lignes trop vides,
    sinon remplir les objets par fill_str.
    """
    if drop_threshold is not None and 0 <= drop_threshold <= 1:
        df = df.dropna(thresh=int(len(df.columns) * (1 - drop_threshold)))
    for col in df.select_dtypes(include=["object"]).columns:
        df[col] = df[col].fillna(fill_str)
    return df


def clean_table(
    conn: pyodbc.Connection,
    table_name: str,
    *,
    drop_duplicates: bool = True,
    drop_null_threshold: Optional[float] = None,
    null_fill_str: str = "",
) -> pd.DataFrame:
    """
    Charge une table, applique transformation & cleaning, retourne le DataFrame.
    """
    logger.info("Traitement table: %s", table_name)
    query = f"SELECT * FROM {table_name}"
    df = pd.read_sql(query, conn)
    logger.info("  Lignes lues: %d", len(df))

    df = _normalize_string_columns(df)
    df = _ensure_typed(df)
    if drop_duplicates:
        df = _remove_duplicates(df)
    df = _handle_nulls(df, drop_threshold=drop_null_threshold, fill_str=null_fill_str)

    logger.info("  Lignes après cleaning: %d", len(df))
    return df


def run_cleaning_job(
    tables: Optional[list[str]] = None,
    drop_duplicates: bool = True,
    drop_null_threshold: Optional[float] = None,
    null_fill_str: str = "",
) -> dict[str, Any]:
    """
    Job principal: connexion au DWH et cleaning de toutes les tables (ou liste fournie).
    Retourne un résumé (stats par table) pour monitoring.
    """
    tables = tables or DWH_TABLES
    results = {}
    with get_dwh_connection() as conn:
        for table in tables:
            try:
                df = clean_table(
                    conn,
                    table,
                    drop_duplicates=drop_duplicates,
                    drop_null_threshold=drop_null_threshold,
                    null_fill_str=null_fill_str,
                )
                results[table] = {"rows": len(df), "columns": len(df.columns), "status": "ok"}
            except Exception as e:
                logger.exception("Erreur table %s: %s", table, e)
                results[table] = {"status": "error", "error": str(e)}
    return results
