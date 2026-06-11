from sqlalchemy import text
from app.database.db import engine


class QueryExecutorService:

    @staticmethod
    def execute(query: str):

        with engine.connect() as connection:
            result = connection.execute(text(query))

            rows = result.fetchall()

            return [dict(row._mapping) for row in rows]