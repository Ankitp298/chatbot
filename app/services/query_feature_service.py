import re


class QueryFeatureService:

    @staticmethod
    def detect_limit(text: str):

        text = text.lower()

        # =========================
        # FIRST N
        # =========================

        first_match = re.search(
            r"first\s+(\d+)",
            text
        )

        if first_match:

            return {
                "limit": int(first_match.group(1)),
                "order": "ASC"
            }

        # =========================
        # LAST N
        # =========================

        last_match = re.search(
            r"last\s+(\d+)",
            text
        )

        if last_match:

            return {
                "limit": int(last_match.group(1)),
                "order": "DESC"
            }

        # =========================
        # DEFAULT
        # =========================

        return {
            "limit": 20,
            "order": None
        }

    @staticmethod
    def detect_aggregation(text: str):

        text = text.lower()

        if "count" in text:
            return "COUNT"

        if "sum" in text:
            return "SUM"

        if "avg" in text:
            return "AVG"

        return None