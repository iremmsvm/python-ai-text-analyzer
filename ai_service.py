class AITextService:
    """
    Mock AI service for business text analysis.
    Can be replaced with real AI APIs (OpenAI, etc.)
    """

    def summarize(self, text: str) -> str:
        return text[:150] + "..." if len(text) > 150 else text

    def sentiment(self, text: str) -> str:
        positive_keywords = ["good", "great", "excellent", "happy", "satisfied"]
        negative_keywords = ["bad", "poor", "problem", "issue", "unsatisfied"]

        text_lower = text.lower()

        if any(word in text_lower for word in positive_keywords):
            return "Positive"
        if any(word in text_lower for word in negative_keywords):
            return "Negative"

        return "Neutral"
