from sqlalchemy import inspect
from app.database.db import engine


class MetadataCache:

    _metadata = None

    @classmethod
    def load_metadata(cls):

        # =========================
        # CACHE
        # =========================

        if cls._metadata:
            return cls._metadata

        inspector = inspect(engine)

        metadata = {
            "tables": {},
            "columns": {},
            "relationships": {}
        }

        tables = inspector.get_table_names()

        # =========================
        # LOOP ALL TABLES
        # =========================

        for table in tables:

            # =========================
            # TABLE ALIASES
            # =========================

            aliases = set()

            # original
            aliases.add(table.lower())

            # singular
            if table.endswith("s"):
                aliases.add(table[:-1].lower())

            # replace underscore
            aliases.add(
                table.replace("_", " ").lower()
            )

            # singular underscore removed
            if table.endswith("s"):

                aliases.add(
                    table[:-1]
                    .replace("_", " ")
                    .lower()
                )

            metadata["tables"][table] = list(aliases)

            # =========================
            # COLUMNS
            # =========================

            metadata["columns"][table] = []

            columns = inspector.get_columns(table)

            for column in columns:

                column_name = (
                    column["name"]
                    .lower()
                )

                metadata["columns"][table].append({

                    "name": column_name,

                    "aliases": [

                        column_name,

                        column_name.replace(
                            "_",
                            " "
                        )
                    ]
                })

            # =========================
            # RELATIONSHIPS
            # =========================

            metadata["relationships"][table] = []

            # =========================
            # REAL FOREIGN KEYS
            # =========================

            foreign_keys = (
                inspector.get_foreign_keys(table)
            )

            for fk in foreign_keys:

                referred_table = fk.get(
                    "referred_table"
                )

                constrained_columns = fk.get(
                    "constrained_columns",
                    []
                )

                referred_columns = fk.get(
                    "referred_columns",
                    []
                )

                if (
                    referred_table and
                    constrained_columns and
                    referred_columns
                ):

                    metadata["relationships"][table].append({

                        "foreign_key":
                            constrained_columns[0],

                        "related_table":
                            referred_table,

                        "related_column":
                            referred_columns[0]
                    })

            # =========================
            # SMART RELATIONSHIP GUESSER
            # =========================

            for column in columns:

                column_name = (
                    column["name"]
                    .lower()
                )

                # user_id
                # teacher_id
                # school_id

                if column_name.endswith("_id"):

                    guessed_table = (
                        column_name
                        .replace("_id", "")
                        + "s"
                    )

                    # check table exists
                    if guessed_table in tables:

                        # avoid duplicate
                        already_exists = any(

                            rel["foreign_key"]
                            == column_name

                            for rel in
                            metadata["relationships"][table]
                        )

                        if not already_exists:

                            metadata["relationships"][table].append({

                                "foreign_key":
                                    column_name,

                                "related_table":
                                    guessed_table,

                                "related_column":
                                    "id"
                            })

        # =========================
        # SAVE CACHE
        # =========================

        cls._metadata = metadata

        return metadata