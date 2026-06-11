import sqlite3
from pathlib import Path

# Database location
DB_DIR = Path("data")
DB_DIR.mkdir(parents=True, exist_ok=True)

SQLITE_DB_PATH = DB_DIR / "table_metadata.db"


def get_sqlite_connection():
    """
    Returns SQLite connection.
    """

    conn = sqlite3.connect(SQLITE_DB_PATH)
    conn.row_factory = sqlite3.Row

    return conn