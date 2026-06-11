from app.services.intent_service import IntentService
from app.services.entity_service import EntityService
from app.services.sql_builder_service import SQLBuilderService
from app.services.validation_service import ValidationService
from app.services.query_executor_service import QueryExecutorService
from app.services.memory_service import MemoryService
from app.services.training_data_service import TrainingDataService
from app.services.query_feature_service import QueryFeatureService
from app.services.join_service import JoinService
from app.services.select_builder_service import SelectBuilderService
from app.utils.logger import logger

class ChatService:
    @staticmethod
    def process(text: str):
        # =========================
        # Detect Intent
        # =========================
        logger.info(f"IN Process Function")

        intent = IntentService.detect_intent(text)

        # =========================
        # Detect Table
        # =========================

        table = EntityService.detect_table(text)

        # use memory if no table found
        if not table:
            table = MemoryService.get_last_table()

        # still no table
        if not table:
            return {
                "success": False,
                "message": "Could not detect table"
            }

        # =========================
        # Detect Columns
        # =========================

        columns = EntityService.detect_columns(
            text=text,
            table=table
        )

        # =========================
        # Detect Filters
        # =========================

        filters = EntityService.detect_filters(text)

        # =========================
        # Detect Joins
        # =========================

        joins = JoinService.detect_joins(
            text=text,
            main_table=table
        )
        # =========================
        # Detect Aggregation
        # =========================

        aggregation = (
            QueryFeatureService.detect_aggregation(text)
        )

        # =========================
        # Detect Limit + Ordering
        # =========================

        limit_data = (
            QueryFeatureService.detect_limit(text)
        )

        # =========================
        # Build SQL Query
        # =========================
        print(limit_data)
        select_fields = SelectBuilderService.build_select(
            text=text,
            main_table=table,
            joins=joins
        )

        query = SQLBuilderService.build_query(
            table=table,
            select_fields=select_fields,
            filters=filters,
            aggregation=aggregation,
            limit_data=limit_data,
            joins=joins
        )

        # =========================
        # Validate Query
        # =========================

        valid = ValidationService.validate(query)

        if not valid:
            return {
                "success": False,
                "message": "Blocked query"
            }

        # =========================
        # Execute Query
        # =========================

        rows = QueryExecutorService.execute(query)

        # =========================
        # Save Memory
        # =========================

        MemoryService.save_table(table)

        # =========================
        # Save Training Data
        # =========================

        TrainingDataService.save(
            question=text,
            sql=query
        )

        # =========================
        # Return Response
        # =========================

        return {
            "success": True,
            "intent": intent,
            "table": table,
            "columns": columns,
            "filters": filters,
            "aggregation": aggregation,
            "query": query,
            "total_rows": len(rows),
            "data": rows
        }