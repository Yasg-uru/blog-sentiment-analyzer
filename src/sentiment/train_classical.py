from transformers import pipeline

_sentiment = pipeline("sentiment-analysis", model="distilbert-base-uncased-finetuned-sst-2-english")

def predict_sentiment(text):
	"""
	Uses DistilBERT to predict sentiment (positive/negative/neutral) of the input text.
	Returns label and score.
	"""
	if not text or len(text.split()) < 5:
		return {"label": "neutral", "score": 0.0}
	result = _sentiment(text[:512])  # Truncate for model input
	label = result[0]["label"].lower()
	score = float(result[0]["score"])
	return {"label": label, "score": score}
