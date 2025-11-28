from fastapi import FastAPI
from pydantic import BaseModel
from src.api import analyze_blog
from src.preprocess import clean_text
from src.summarizer import summarize_one_line
from src.sentiment.train_classical import predict_sentiment

app = FastAPI()

class BlogRequest(BaseModel):
    url: str

class TextRequest(BaseModel):
    text: str

@app.post("/analyze")
def analyze_blog_endpoint(request: BlogRequest):
    """
    Accepts a blog URL and returns summary and sentiment analysis.
    """
    result = analyze_blog(request.url)
    return result

@app.post("/sentiment")
def sentiment_endpoint(request: TextRequest):
    """
    Accepts raw text and returns sentiment analysis result and one-line summary.
    """
    cleaned = clean_text(request.text)
    if not cleaned:
        return {"error": "Text could not be processed or is not in English."}
    sentiment = predict_sentiment(cleaned)
    summary = summarize_one_line(cleaned)
    return {"sentiment": sentiment, "summary": summary}

# For local testing, run: uvicorn src.server:app --reload
