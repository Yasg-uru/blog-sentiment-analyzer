from fastapi import FastAPI, Query
from pydantic import BaseModel
from src.api import analyze_blog

app = FastAPI()

class BlogRequest(BaseModel):
    url: str

@app.post("/analyze")
def analyze_blog_endpoint(request: BlogRequest):
    """
    Accepts a blog URL and returns summary and sentiment analysis.
    """
    result = analyze_blog(request.url)
    return result

# For local testing, run: uvicorn src.server:app --reload
