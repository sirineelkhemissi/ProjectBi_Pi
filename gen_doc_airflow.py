# -*- coding: utf-8 -*-
"""Génère le fichier Word: Apache Airflow + explication kol fichier - bel tounsi latin."""
from pathlib import Path

try:
    from docx import Document
    from docx.shared import Pt, Cm
    from docx.enum.text import WD_ALIGN_PARAGRAPH
except ImportError:
    raise SystemExit("Installe: pip install python-docx")

doc = Document()
style = doc.styles["Normal"]
style.font.size = Pt(11)
style.font.name = "Calibri"

# ---- Titre principal ----
t = doc.add_heading("Apache Airflow w Projet DWH – Tfasser w Kol Fichier", 0)
t.alignment = WD_ALIGN_PARAGRAPH.CENTER

# ========== 1. CHNEYA APACHE AIRFLOW ==========
doc.add_heading("1. Chneya Apache Airflow ?", level=1)
p = doc.add_paragraph()
p.add_run("Apache Airflow").bold = True
p.add_run(
    " howa outil mta3 orchestration w scheduling mta3 les tâches (jobs) b forme automatique. "
    "Yesta3melou f data pipelines (ETL), bach les étapes eli t7ott fihom (extraction, transformation, "
    "cleaning, chargement) tetsir automatiquement w b ordre m7taram. Fih interface web bach tchouf "
    "kol chay (DAGs, logs, success/failure) w t7ott schedule: kol yom, kol se3a, etc."
)

# ========== 2. OBJECTIF MEL APACHE AIRFLOW ==========
doc.add_heading("2. Chneya objectif mta3 Apache Airflow ?", level=1)
doc.add_paragraph(
    "El objectifs el principalin:"
)
objectifs = [
    "Orchestration: t7ott ordre mta3 execution mta3 les tâches (task 1 w ba3dha task 2, etc.).",
    "Scheduling: t7ott schedule (kol yom, kol se3a) bach el pipeline yemchi w7dou b automatique.",
    "Monitoring w logs: tchouf minou success, minou fail, w t9ra les logs mta3 kol task.",
    "Retries w alerting: el task idha fail, tnejem t7ott retry w/ou alert (email, Slack, etc.).",
    "Replay: tnejem t3awed t7ott run mta3 DAG b date eli 7abit.",
]
for o in objectifs:
    doc.add_paragraph(o, style="List Bullet")
doc.add_paragraph(
    "F projetna: Airflow yorchestre job mta3 transformation w cleaning mta3 base DWH (normalize, typed, "
    "no duplicates/nulls) b automatique, w ylogi les résultats."
)

# ========== 3. KIFEH TETT5DEM (KIFEH YEKHDEM) ==========
doc.add_heading("3. Kifeh Apache Airflow yett5dem ?", level=1)
doc.add_paragraph(
    "Airflow yekhdem b concept mta3 "
)
p = doc.add_paragraph()
p.add_run("DAG (Directed Acyclic Graph)").bold = True
p.add_run(
    ": graphe m tâches (tasks) li ma yt3awedch b cycle. Kol DAG fih:"
)
concepts = [
    "Tasks: kol task howa 3amaleya (Python, SQL, Bash, etc.). F 7achitna: PythonOperator bach yestanna run_cleaning_job.",
    "Dependencies: t7ott minou yekhdem 9oddam (cleaning_subjob >> monitoring_summary = cleaning w ba3dha monitoring).",
    "Scheduler: Airflow yeb3ath kol X time (f 7achitna @daily) w ye3mel run mta3 DAG.",
    "Executor: yekhdem les tasks (local, Celery, Kubernetes, etc.).",
    "Metadata DB: y7ott fih state mta3 kol run (success, failed, running) w XCom (echange data bin tasks).",
]
for c in concepts:
    doc.add_paragraph(c, style="List Bullet")
doc.add_paragraph(
    "Marra t7ott DAG f dossier dags/, Airflow yodhoub lih w yzhar f UI. Men l UI tnejem ttrigger run w tchouf logs."
)

# ========== 4. KOL FICHIER FSARHA ==========
doc.add_heading("4. Kol fichier f el projet – Fsorha", level=1)

# ---- config/connections.py ----
doc.add_heading("config/connections.py", level=2)
doc.add_paragraph(
    "Fih configuration mta3 connexion l base DWH (SQL Server): server, port, database, username, password. "
    "Class DbConfig t7ott kol el paramètres w get_connection_string() traja3 chaîne mta3 connexion pyodbc. "
    "get_dwh_config() traja3 config (men variables d'environnement wala valeurs par défaut: DESKTOP-MRD5I5A, "
    "1434, DWH, pipisirine, 0000). Objectif: centraliser config w ma t7ottch el password f el code."
)

# ---- config/__init__.py ----
doc.add_heading("config/__init__.py", level=2)
doc.add_paragraph(
    "Fichier init mta3 package config: yexport get_dwh_config w DbConfig bach el reste mta3 el projet yesta3melhom "
    "b import simple (from config import get_dwh_config)."
)

# ---- db/connection.py ----
doc.add_heading("db/connection.py", level=2)
doc.add_paragraph(
    "Yesta3mel get_dwh_config() w yebni connexion pyodbc l DWH. get_dwh_connection() howa context manager "
    "(with get_dwh_connection() as conn): marra t5las el bloc, el connexion tetsakkar w7dha. Objectif: "
    "connexion propre w ma tansaach tesakkar, w logging mta3 open/close."
)

# ---- db/__init__.py ----
doc.add_heading("db/__init__.py", level=2)
doc.add_paragraph(
    "Yexport get_dwh_connection bach tnejem t7ott: from db import get_dwh_connection."
)

# ---- jobs/cleaning.py ----
doc.add_heading("jobs/cleaning.py", level=2)
doc.add_paragraph(
    "Fih logique mta3 Transformation & Cleaning 3la tables DWH:"
)
cleaning_points = [
    "DWH_TABLES: liste mta3 tables (Dim_Acitivity_Type, Dim_Date, Dim_Encadrement, Dim_Holiday, Dim_Lieu, Dim_Unite, Fact_Scouts_Factory).",
    "Normalize: trim w nettoyage espaces 3la colonnes string (_normalize_string_columns).",
    "Typed: conversion types (dates, etc.) (_ensure_typed).",
    "No duplicates: suppression doublons (_remove_duplicates).",
    "No nulls: gestion nulls (fill wala drop selon paramètres) (_handle_nulls).",
    "clean_table(): yekhdem 3la table wa7da (read SQL, cleaning, return DataFrame).",
    "run_cleaning_job(): yconnecti l DWH w yekhdem 3la kol tables w yraja3 résumé (rows, status ok/error) bach monitoring.",
]
for cp in cleaning_points:
    doc.add_paragraph(cp, style="List Bullet")
doc.add_paragraph(
    "Objectif: data propre (normalized, typed, bla doublons w bla nulls) bach el DWH yekhdem mli7."
)

# ---- jobs/__init__.py ----
doc.add_heading("jobs/__init__.py", level=2)
doc.add_paragraph(
    "Yexport run_cleaning_job, clean_table, DWH_TABLES bach Airflow w run_etl yesta3mlouhom."
)

# ---- dags/dwh_etl_dag.py ----
doc.add_heading("dags/dwh_etl_dag.py", level=2)
doc.add_paragraph(
    "DAG Airflow mta3 projetna:"
)
dag_points = [
    "dwh_transformation_cleaning: id mta3 DAG, schedule @daily, start_date days_ago(1).",
    "cleaning_subjob (PythonOperator): yestanna run_cleaning_job() w y7ott résultat f XCom (cleaning_results).",
    "monitoring_summary (PythonOperator): ya9ra cleaning_results men XCom w ylogi résumé (combien OK, combien error).",
    "Dependency: cleaning_subjob >> monitoring_summary (cleaning 9oddam, monitoring ba3dha).",
]
for dp in dag_points:
    doc.add_paragraph(dp, style="List Bullet")
doc.add_paragraph(
    "Objectif: automation mta3 job cleaning kol yom w monitoring b logs Airflow. Marra t7ott ce fichier f dossier "
    "dags mta3 Airflow, el DAG yodhoub w yekhdem selon schedule."
)

# ---- run_etl.py ----
doc.add_heading("run_etl.py", level=2)
doc.add_paragraph(
    "Point d'entrée bach tkemmel el job bla ma testa3mel Airflow: python run_etl.py. Yesta3mel get_dwh_config() "
    "w run_cleaning_job(), ylogi connexion w résumé (kol table w status). Objectif: test w execution manuelle "
    "mta3 même logique eli f Airflow."
)

# ---- requirements.txt ----
doc.add_heading("requirements.txt", level=2)
doc.add_paragraph(
    "Fih dependencies: pyodbc (connexion SQL Server), pandas (transformation data), apache-airflow (orchestration). "
    "Objectif: pip install -r requirements.txt bach t7ott environment mli7."
)

# ---- Résumé ----
doc.add_heading("5. Résumé", level=1)
doc.add_paragraph(
    "Apache Airflow howa outil orchestration w scheduling; objectif mta3ou automation mta3 pipelines w monitoring. "
    "F projetna: config/ w db/ y7ottou connexion DWH, jobs/cleaning.py yekhdem transformation w cleaning 3la tables, "
    "dags/dwh_etl_dag.py yorchestre el job b Airflow (sub-job + monitoring), run_etl.py yekhdem el job b manual. "
    "Kol fichier fih roulou w ykammel l'autre bach el pipeline yemchi mli7."
)

out = Path(__file__).parent / "Apache_Airflow_Projet_DWH_Tounsi.docx"
doc.save(out)
print("Fichier Word mawjoud:", out)
