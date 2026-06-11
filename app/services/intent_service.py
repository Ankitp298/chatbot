from app.utils.constants import INTENT_KEYWORDS


class IntentService:

    @staticmethod
    def detect_intent(text: str):
        text = text.lower()

        for keyword, intent in INTENT_KEYWORDS.items():
            if keyword in text:
                return intent

        return "select"