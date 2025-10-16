from fastapi import FastAPI, Request
from transformers import pipeline

app = FastAPI()

# Load model once (cached in memory)
sentiment_analyzer = pipeline("sentiment-analysis")

@app.get("/")
def home():
    return {"message": "AI API is running!"}

@app.post("/analyze")
async def analyze(request: Request):
    data = await request.json()
    text = data.get("text", "")
    if not text:
        return {"error": "Please provide a 'text' field"}

    result = sentiment_analyzer(text)
    return {"result": result}
