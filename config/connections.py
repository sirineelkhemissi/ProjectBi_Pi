"""
Connections & Configuration - SQL Server DWH
"""
import os
from dataclasses import dataclass
from typing import Optional


@dataclass
class DbConfig:
    server: str
    port: str
    database: str
    username: str
    password: str
    driver: str = "{ODBC Driver 17 for SQL Server}"
    encrypt: str = "yes"
    trust_server_certificate: str = "yes"

    def get_connection_string(self) -> str:
        return (
            f"DRIVER={self.driver};"
            f"SERVER={self.server},{self.port};"
            f"DATABASE={self.database};"
            f"UID={self.username};"
            f"PWD={self.password};"
            f"Encrypt={self.encrypt};TrustServerCertificate={self.trust_server_certificate};"
        )


def get_dwh_config() -> DbConfig:
    """Configuration pour la base DWH (depuis variables d'environnement ou défauts)."""
    return DbConfig(
        server=os.getenv("DWH_SERVER", "DESKTOP-MRD5I5A"),
        port=os.getenv("DWH_PORT", "1434"),
        database=os.getenv("DWH_DATABASE", "DWH"),
        username=os.getenv("DWH_USER", "pipisirine"),
        password=os.getenv("DWH_PASSWORD", "0000"),
    )
