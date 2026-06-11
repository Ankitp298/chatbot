class ValidationService:

    BLOCKED_KEYWORDS = [
        "drop",
        "delete",
        "truncate",
        "update",
        "alter",
        "insert"
    ]

    @staticmethod
    def validate(query: str):

        lower_query = query.lower()

        for keyword in ValidationService.BLOCKED_KEYWORDS:
            if keyword in lower_query:
                return False

        return True