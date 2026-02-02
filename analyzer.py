from ai_service import AITextService


def analyze_text(text: str):
    ai_service = AITextService()

    summary = ai_service.summarize(text)
    sentiment = ai_service.sentiment(text)

    print("Text Summary:")
    print(summary)

    print("\nSentiment:")
    print(sentiment)


if __name__ == "__main__":
    sample_text = """
    The customer is generally satisfied with the service,
    but there is an issue with delivery time.
    """

    analyze_text(sample_text)
