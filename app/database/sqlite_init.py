from app.database.sqlite_db import get_sqlite_connection
from app.utils.logger import logger


def initialize_sqlite():

    logger.info("Initializing Table Metadata SQLite Database")

    conn = get_sqlite_connection()

    cursor = conn.cursor()

    cursor.execute(
        """
        CREATE TABLE IF NOT EXISTS table_metadata
        (
            id INTEGER PRIMARY KEY AUTOINCREMENT,

            table_name TEXT NOT NULL,

            table_columns TEXT NOT NULL,

            primary_key TEXT NOT NULL,

            foreign_keys TEXT NOT NULL,

            related_tables TEXT NOT NULL,

            created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP,

            updated_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP
        )
        """
    )

    conn.commit()
    conn.close()

    logger.info("Table Metadata SQLite initialized successfully")