import json

from app.database.sqlite_db import get_sqlite_connection
from app.models.table_model import TableRequest
from app.utils.logger import logger


class SQLiteTableService:

    @staticmethod
    def upsert_table(
        request: TableRequest,
        columns: list
    ):
        """
        Create:
            id = None  -> INSERT

        Update:
            id != None -> UPDATE by id

        Table columns are received from TableService cache,
        so there is NO MySQL inspect() call here.
        """

        logger.info(
            f"SQLite Upsert Started : {request.table}"
        )

        foreign_keys = json.dumps(
            [fk.model_dump() for fk in request.foreignKeys]
        )

        related_tables = json.dumps(
            request.relatedTables
        )

        table_columns = json.dumps(columns)

        conn = get_sqlite_connection()
        cursor = conn.cursor()

        try:

            # ==========================================
            # UPDATE
            # ==========================================

            if request.id is not None:

                cursor.execute(
                    """
                    UPDATE table_metadata
                    SET
                        table_name = ?,
                        table_columns = ?,
                        primary_key = ?,
                        foreign_keys = ?,
                        related_tables = ?,
                        updated_at = CURRENT_TIMESTAMP
                    WHERE id = ?
                    """,
                    (
                        request.table,
                        table_columns,
                        request.primaryKey,
                        foreign_keys,
                        related_tables,
                        request.id
                    )
                )

                if cursor.rowcount == 0:

                    conn.close()

                    return {
                        "success": False,
                        "operation": "update",
                        "message": f"Record with id '{request.id}' not found."
                    }

                conn.commit()

                logger.info(
                    f"Table Updated : {request.table}"
                )

                return {
                    "success": True,
                    "operation": "updated",
                    "id": request.id,
                    "table": request.table
                }

            # ==========================================
            # INSERT
            # ==========================================

            cursor.execute(
                """
                SELECT id
                FROM table_metadata
                WHERE table_name = ?
                """,
                (request.table,)
            )

            existing = cursor.fetchone()

            if existing:

                conn.close()

                return {
                    "success": False,
                    "operation": "validation",
                    "message": f"Table '{request.table}' already exists.",
                    "id": existing["id"]
                }

            cursor.execute(
                """
                INSERT INTO table_metadata
                (
                    table_name,
                    table_columns,
                    primary_key,
                    foreign_keys,
                    related_tables
                )
                VALUES
                (?, ?, ?, ?, ?)
                """,
                (
                    request.table,
                    table_columns,
                    request.primaryKey,
                    foreign_keys,
                    related_tables
                )
            )

            table_id = cursor.lastrowid

            conn.commit()

            logger.info(
                f"Table Created : {request.table}"
            )

            return {
                "success": True,
                "operation": "created",
                "id": table_id,
                "table": request.table
            }

        except Exception as e:

            conn.rollback()

            logger.exception(
                f"SQLite Upsert Failed : {str(e)}"
            )

            return {
                "success": False,
                "operation": "upsert",
                "message": str(e)
            }

        finally:

            conn.close()

    @staticmethod
    def get(
        id: int = None,
        table_name: str = None
    ):

        conn = get_sqlite_connection()
        cursor = conn.cursor()

        try:

            # ==========================================
            # GET BY ID
            # ==========================================

            if id is not None:

                cursor.execute(
                    """
                    SELECT *
                    FROM table_metadata
                    WHERE id = ?
                    """,
                    (id,)
                )

                row = cursor.fetchone()

                if row is None:
                    return None

                return {
                    "id": row["id"],
                    "table": row["table_name"],
                    "columns": json.loads(row["table_columns"]),
                    "primaryKey": row["primary_key"],
                    "foreignKeys": json.loads(row["foreign_keys"]),
                    "relatedTables": json.loads(row["related_tables"])
                }

            # ==========================================
            # GET BY TABLE NAME
            # ==========================================

            if table_name:

                cursor.execute(
                    """
                    SELECT *
                    FROM table_metadata
                    WHERE table_name = ?
                    """,
                    (table_name,)
                )

                row = cursor.fetchone()

                if row is None:
                    return None

                return {
                    "id": row["id"],
                    "table": row["table_name"],
                    "columns": json.loads(row["table_columns"]),
                    "primaryKey": row["primary_key"],
                    "foreignKeys": json.loads(row["foreign_keys"]),
                    "relatedTables": json.loads(row["related_tables"])
                }

            # ==========================================
            # GET ALL
            # ==========================================

            cursor.execute(
                """
                SELECT *
                FROM table_metadata
                ORDER BY table_name
                """
            )

            rows = cursor.fetchall()

            data = []

            for row in rows:

                data.append({
                    "id": row["id"],
                    "table": row["table_name"],
                    "columns": json.loads(row["table_columns"]),
                    "primaryKey": row["primary_key"],
                    "foreignKeys": json.loads(row["foreign_keys"]),
                    "relatedTables": json.loads(row["related_tables"])
                })

            return data

        finally:

            conn.close()

    @staticmethod
    def delete(id: int):

        logger.info(
            f"Deleting Table Metadata : {id}"
        )

        conn = get_sqlite_connection()
        cursor = conn.cursor()

        try:

            cursor.execute(
                """
                DELETE
                FROM table_metadata
                WHERE id = ?
                """,
                (id,)
            )

            if cursor.rowcount == 0:

                return {
                    "success": False,
                    "operation": "delete",
                    "id": id,
                    "message": "Table metadata not found."
                }

            conn.commit()

            logger.info(
                f"Table Metadata Deleted : {id}"
            )

            return {
                "success": True,
                "operation": "deleted",
                "id": id
            }

        except Exception as e:

            conn.rollback()

            logger.exception(
                f"Delete Failed : {str(e)}"
            )

            return {
                "success": False,
                "operation": "delete",
                "message": str(e)
            }

        finally:

            conn.close()