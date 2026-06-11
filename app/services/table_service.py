from sqlalchemy import inspect

from app.database.db import engine
from app.models.table_model import TableRequest
from app.services.sqlite_table_service import SQLiteTableService
from app.utils.logger import logger


class TableService:

    # Cache:
    # {
    #     "students": ["id", "name", "class_id"],
    #     "teachers": ["id", "name"]
    # }
    TABLE_CACHE = {}

    @classmethod
    def load_table_cache(cls):

        logger.info("Loading database table cache...")

        inspector = inspect(engine)

        cache = {}

        for table in inspector.get_table_names():

            cache[table] = [
                column["name"]
                for column in inspector.get_columns(table)
            ]

        cls.TABLE_CACHE = cache

        logger.info(
            f"Loaded {len(cache)} tables into cache."
        )

    @staticmethod
    def upsert_table(request: TableRequest):

        logger.info(
            f"Processing table : {request.table}"
        )

        if not request.table.strip():

            return {
                "success": False,
                "operation": "validation",
                "message": "Table name cannot be empty."
            }

        if request.table not in TableService.TABLE_CACHE:

            return {
                "success": False,
                "operation": "validation",
                "message": f"Table '{request.table}' does not exist."
            }

        return SQLiteTableService.upsert_table(
            request=request,
            columns=TableService.TABLE_CACHE[
                request.table
            ]
        )

    @staticmethod
    def get(
        id=None,
        table_name=None
    ):

        data = SQLiteTableService.get(
            id=id,
            table_name=table_name
        )

        if data is None:

            return {
                "success": False,
                "operation": "get",
                "message": "Table metadata not found."
            }

        if isinstance(data, list):

            return {
                "success": True,
                "operation": "list",
                "total": len(data),
                "data": data
            }

        return {
            "success": True,
            "operation": "get",
            "data": data
        }

    @staticmethod
    def delete(id):

        return SQLiteTableService.delete(id)