# NLP Sentiment Analysis

Academic natural language processing exercise using TextBlob to analyze five example English sentences and customer reviews.

## Method
TextBlob produces polarity and subjectivity scores. Positive polarity is labeled Positive, negative polarity Negative, and zero Neutral. The script prints each sentence and its scores.

## Reproduce
```bash
python -m venv .venv
# Activate the environment for your operating system.
python -m pip install textblob
python sentiment_analysis.py
```

## Business relevance
Sentiment analysis can support exploratory customer feedback triage. The example is a small demonstration, not a validated customer analytics system.

## Limitations and next steps
There is no labeled test set or measured classification accuracy. Lexicon-based sentiment can miss sarcasm, context and domain-specific language. Subjectivity is not a measure of factual truth. Future work could evaluate a labeled dataset using macro-F1 and compare against a supervised baseline.

Part of the AI academic portfolio. Original implementation preserved.
