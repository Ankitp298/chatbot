from app.database.metadata_cache import MetadataCache


class JoinService:

    @staticmethod
    def detect_joins(text: str, main_table: str):

        text = text.lower()

        metadata = MetadataCache.load_metadata()

        joins = []

        relationships = metadata["relationships"].get(
            main_table,
            []
        )

        for relation in relationships:

            related_table = relation["related_table"]

            singular = related_table.rstrip("s")

            if (
                related_table.lower() in text or
                singular.lower() in text
            ):

                joins.append({

                    "foreign_key":
                        relation["foreign_key"],

                    "related_table":
                        related_table,

                    "related_column":
                        relation["related_column"]
                })

        return joins