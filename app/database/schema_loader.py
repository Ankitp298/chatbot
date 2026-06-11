from sqlalchemy import inspect
from app.database.db import engine


def load_schema():
    inspector = inspect(engine)

    schema = {}

    for table in inspector.get_table_names():
        columns = []

        for column in inspector.get_columns(table):
            columns.append(column['name'])

        schema[table] = columns

    return schema