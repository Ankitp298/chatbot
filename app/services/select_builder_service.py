from app.database.metadata_cache import MetadataCache
from rapidfuzz import fuzz


class SelectBuilderService:

    @staticmethod
    def build_select(text: str, main_table: str, joins: list):

        text = text.lower()

        metadata = MetadataCache.load_metadata()

        select_fields = []

        # =========================
        # MAIN TABLE COLUMNS
        # =========================
        main_columns = metadata["columns"].get(main_table, [])

        for col in main_columns:

            for alias in col["aliases"]:

                if alias in text:

                    select_fields.append(
                        f"{main_table}.{col['name']}"
                    )

        # =========================
        # JOIN TABLE COLUMNS
        # =========================
        for join in joins:

            table = join["related_table"]

            columns = metadata["columns"].get(table, [])

            for col in columns:

                for alias in col["aliases"]:

                    if alias in text:

                        select_fields.append(
                            f"{table}.{col['name']}"
                        )

        # =========================
        # DEFAULT FALLBACK
        # =========================
        if not select_fields:

            select_fields.append(f"{main_table}.*")

        return list(set(select_fields))