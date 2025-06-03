from textblob import TextBlob

# Lista de frases simuladas (reviews de clientes)
reviews = [
    "I am handsome",
    "the world is ending.",
    "It's okay, does the job but nothing special.",
    "Absolutely fantastic experience, will buy again.",
    "Terrible quality, broke after one day."
]

# Analizar cada frase
for review in reviews:
    blob = TextBlob(review)
    polarity = blob.sentiment.polarity
    subjectivity = blob.sentiment.subjectivity

    if polarity > 0:
        sentiment = "Positive"
    elif polarity < 0:
        sentiment = "Negative"
    else:
        sentiment = "Neutral"

    print(f"Review: {review}")
    print(f" Sentiment: {sentiment} (Polarity: {polarity:.2f}, Subjectivity: {subjectivity:.2f})")
    print("-" * 50)
