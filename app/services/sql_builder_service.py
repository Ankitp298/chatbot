class SQLBuilderService:

    # @staticmethod
    # def build_query(
    #     table,
    #     columns,
    #     filters,
    #     aggregation,
    #     limit_data,
    #     joins
    # ):

    #     # =========================
    #     # SELECT COLUMNS
    #     # =========================

    #     if columns:
    #         column_text = ", ".join(columns)
    #     else:
    #         column_text = f"{table}.*"

    #     # =========================
    #     # AGGREGATION
    #     # =========================

    #     if aggregation == "COUNT":

    #         query = (
    #             f"SELECT COUNT(*) as total "
    #             f"FROM {table}"
    #         )

    #     elif aggregation == "SUM" and columns:

    #         query = (
    #             f"SELECT SUM({columns[0]}) as total "
    #             f"FROM {table}"
    #         )

    #     elif aggregation == "AVG" and columns:

    #         query = (
    #             f"SELECT AVG({columns[0]}) as average "
    #             f"FROM {table}"
    #         )

    #     else:

    #         query = (
    #             f"SELECT {column_text} "
    #             f"FROM {table}"
    #         )

    #     # =========================
    #     # JOINS
    #     # =========================

    #     for join in joins:

    #         query += (
    #             f" JOIN {join['related_table']}"
    #             f" ON {table}.{join['foreign_key']}"
    #             f" = {join['related_table']}."
    #             f"{join['related_column']}"
    #         )

    #     # =========================
    #     # FILTERS
    #     # =========================

    #     if filters:

    #         query += (
    #             " WHERE " +
    #             " AND ".join(filters)
    #         )

    #     # =========================
    #     # ORDERING
    #     # =========================

    #     if limit_data["order"]:

    #         query += (
    #             f" ORDER BY {table}.id "
    #             f"{limit_data['order']}"
    #         )

    #     # =========================
    #     # LIMIT
    #     # =========================

    #     query += (
    #         f" LIMIT {limit_data['limit']}"
    #     )

    #     return query

    @staticmethod
    def build_query(
        table,
        select_fields,
        filters,
        aggregation,
        limit_data,
        joins
    ):

        # =========================
        # SELECT
        # =========================
        select_text = ", ".join(select_fields)

        # =========================
        # BASE QUERY
        # =========================
        query = f"SELECT {select_text} FROM {table}"

        # =========================
        # JOINS
        # =========================
        for join in joins:

            query += (
                f" JOIN {join['related_table']}"
                f" ON {table}.{join['foreign_key']}"
                f" = {join['related_table']}."
                f"{join['related_column']}"
            )

        # =========================
        # FILTERS
        # =========================
        if filters:
            query += " WHERE " + " AND ".join(filters)

        # =========================
        # ORDERING
        # =========================
        if limit_data["order"]:
            query += f" ORDER BY {table}.id {limit_data['order']}"

        # =========================
        # LIMIT
        # =========================
        query += f" LIMIT {limit_data['limit']}"

        return query