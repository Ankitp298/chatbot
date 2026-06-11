from rapidfuzz import fuzz
import re
from app.database.metadata_cache import MetadataCache


class EntityService:

    @staticmethod
    def detect_table(text: str):

        text = text.lower()

        metadata = MetadataCache.load_metadata()

        best_score = 0
        best_table = None

        for table, aliases in metadata["tables"].items():

            for alias in aliases:

                score = fuzz.partial_ratio(
                    alias,
                    text
                )

                if score > best_score and score > 70:
                    best_score = score
                    best_table = table

        return best_table

    @staticmethod
    def detect_columns(text: str, table: str):

        text = text.lower()

        metadata = MetadataCache.load_metadata()

        detected_columns = []

        table_columns = metadata["columns"].get(
            table,
            []
        )

        for column in table_columns:

            for alias in column["aliases"]:

                score = fuzz.partial_ratio(
                    alias,
                    text
                )

                if score > 80:

                    detected_columns.append(
                        column["name"]
                    )

        # remove duplicate
        detected_columns = list(
            set(detected_columns)
        )

        # IMPORTANT
        # if aggregation exists and no column
        # detect first numeric column later

        return detected_columns


    @staticmethod
    def detect_filters(text: str):

        filters = []

        text = text.lower()

        # =========================
        # ACTIVE
        # =========================

        if "active" in text:
            filters.append("is_active = 1")

        # =========================
        # DELETED
        # =========================

        if "deleted" in text:
            filters.append("is_deleted = 1")

        # =========================
        # GREATER THAN
        # =========================

        greater_match = re.search(
            r"(\\w+)\\s+greater than\\s+(\\d+)",
            text
        )

        if greater_match:

            column = greater_match.group(1)
            value = greater_match.group(2)

            filters.append(
                f"{column} > {value}"
            )

        # =========================
        # LESS THAN
        # =========================

        less_match = re.search(
            r"(\\w+)\\s+less than\\s+(\\d+)",
            text
        )

        if less_match:

            column = less_match.group(1)
            value = less_match.group(2)

            filters.append(
                f"{column} < {value}"
            )

        # =========================
        # EQUAL
        # =========================

        equal_match = re.search(
            r"(\\w+)\\s*=\\s*(\\d+)",
            text
        )

        if equal_match:

            column = equal_match.group(1)
            value = equal_match.group(2)

            filters.append(
                f"{column} = {value}"
            )

        return filters